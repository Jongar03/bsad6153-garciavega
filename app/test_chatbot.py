import unittest
import json
import requests
from pathlib import Path
from unittest.mock import patch, Mock
from app.chat_tools import run_tool
from app.chatbot import ask


class ChatSafetyTests(unittest.TestCase):
    @patch.dict('os.environ', {'OPENROUTER_API_KEY':'fake','OPENROUTER_MODEL':'example:free'})
    @patch('app.chatbot.requests.get')
    def test_connection_diagnostics_never_expose_exception_details(self, get):
        for error, category in [
            (requests.exceptions.InvalidHeader, 'invalid_header'),
            (requests.exceptions.ProxyError, 'proxy_error'),
            (requests.exceptions.SSLError, 'tls_error'),
            (requests.exceptions.Timeout, 'timeout'),
            (requests.exceptions.ConnectionError, 'connection_error'),
        ]:
            with self.subTest(category=category):
                get.side_effect = error('secret-key-and-private-proxy')
                result = ask('hello')
                self.assertEqual(result['connection_diagnostic'],
                                 {'stage':'key_verification', 'category':category})
                self.assertNotIn('secret-key-and-private-proxy', json.dumps(result))
                self.assertEqual(result['tool_calls'], [])

    @patch.dict('os.environ', {'APP_DATABASE_URL':'', 'AGENT_DATABASE_URL':'', 'APP_PASSWORD':'test-only-password'})
    def test_password_gate_and_signed_in_chat(self):
        from streamlit.testing.v1 import AppTest
        app = AppTest.from_file(str(Path(__file__).with_name('streamlit_app.py')), default_timeout=20).run()
        self.assertFalse(app.exception)
        self.assertEqual(len(app.chat_input),0)
        app.session_state['signed_in'] = True
        app.run()
        self.assertFalse(app.exception)
        self.assertEqual(len(app.chat_input),1)

    @patch('app.chat_tools.read')
    def test_invalid_inputs_never_reach_database(self, read):
        for name, args in [('get_team_stats', {'metric':'form','team':'','days':True}),
                           ('get_team_stats', {'metric':'DROP TABLE','team':'','days':30}),
                           ('get_matches', {'team':'%','opponent':'Liverpool'}),
                           ('get_coverage', {'sql':'SELECT 1'}), ('execute_sql', {})]:
            self.assertTrue(run_tool(name,args)['error'])
        read.assert_not_called()

    @patch('app.chatbot.requests.get')
    def test_limits_before_api(self, get):
        self.assertEqual(ask('x'*1001)['status'], 'limit')
        self.assertEqual(ask('hello',20)['status'], 'limit')
        get.assert_not_called()

    @patch.dict('os.environ', {'OPENROUTER_API_KEY':'fake','OPENROUTER_MODEL':'paid/model'})
    @patch('app.chatbot.requests.get')
    def test_paid_model_refused(self,get):
        self.assertEqual(ask('hello')['status'], 'configuration')
        get.assert_not_called()

    @patch.dict('os.environ', {'OPENROUTER_API_KEY':'fake','OPENROUTER_MODEL':'example:free'})
    @patch('app.chatbot.requests.post')
    @patch('app.chatbot.requests.get')
    def test_nonzero_key_cap_refused(self,get,post):
        get.return_value = Mock(status_code=200)
        get.return_value.json.return_value = {'data':{'limit':None}}
        self.assertEqual(ask('hello')['status'], 'configuration')
        post.assert_not_called()

    @patch.dict('os.environ', {'OPENROUTER_API_KEY':'fake','OPENROUTER_MODEL':'example:free'})
    @patch('app.chatbot.run_tool')
    @patch('app.chatbot.requests.post')
    @patch('app.chatbot.requests.get')
    def test_stale_warning_and_actual_sources(self,get,post,tool):
        get.return_value = Mock(status_code=200)
        get.return_value.json.return_value = {'data':{'limit':0}}
        tool.return_value = {'tool':'get_data_freshness','arguments':{},'row_count':5,
                            'error':False,'result':{'stale_or_unverified':True}}
        post.return_value = Mock(status_code=200)
        post.return_value.json.return_value = {'choices':[{'message':{'content':'Cannot answer.'},'finish_reason':'stop'}],
                                               'usage':{'prompt_tokens':10,'completion_tokens':5}}
        result = ask('hello')
        self.assertTrue(result['answer'].startswith('Warning:'))
        self.assertIn('get_data_freshness({}) → 5 rows',result['answer'])
        self.assertEqual(result['input_tokens'],10)
        self.assertEqual(post.call_args.kwargs['json']['provider']['max_price'], {'prompt':0,'completion':0})

    @patch.dict('os.environ', {'OPENROUTER_API_KEY':'fake','OPENROUTER_MODEL':'example:free'})
    @patch('app.chatbot.run_tool')
    @patch('app.chatbot.requests.post')
    @patch('app.chatbot.requests.get')
    def test_function_call_loop_and_rate_limit(self,get,post,tool):
        get.return_value = Mock(status_code=200)
        get.return_value.json.return_value = {'data':{'limit':0}}
        tool.side_effect = [
            {'tool':'get_data_freshness','arguments':{},'row_count':5,'error':False,
             'result':{'stale_or_unverified':False}},
            {'tool':'get_matches','arguments':{'team':'Arsenal','opponent':'Liverpool'},
             'row_count':0,'error':False,'result':{'rows':[]}}]
        first = Mock(status_code=200)
        first.json.return_value = {'choices':[{'message':{'content':None,'tool_calls':[
            {'id':'call1','type':'function','function':{'name':'get_matches',
             'arguments':'{"team":"Arsenal","opponent":"Liverpool"}'}}]}, 'finish_reason':'tool_calls'}],
            'usage':{'prompt_tokens':100,'completion_tokens':20}}
        limited = Mock(status_code=429,headers={'Retry-After':'12'})
        post.side_effect = [first,limited]
        result = ask('Arsenal vs Liverpool?')
        self.assertEqual(result['status'],'rate_limited')
        self.assertEqual(result['retry_after'],12)
        self.assertEqual(result['input_tokens'],100)
        self.assertEqual(result['tool_calls'][1]['row_count'],0)
        self.assertEqual(post.call_args.kwargs['json']['messages'][-1]['tool_call_id'],'call1')


if __name__ == '__main__':
    unittest.main()
