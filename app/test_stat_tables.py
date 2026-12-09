import unittest
from unittest.mock import patch, Mock
from app.stat_tables import render_all_team_stats
from app.chatbot import ask


class TableTests(unittest.TestCase):
    def test_single_team_form_uses_explicit_outcomes_and_match_window(self):
        entry = dict(tool='get_team_stats', error=False,
                     arguments=dict(metric='form', team='Liverpool', days=5),
                     result=dict(rows=[dict(team='Liverpool FC', league='Premier League',
                         matches_counted=5, wins=3, draws=1, losses=1, points=10,
                         first_match='2026-11-08', last_match='2026-12-05')]))
        answer = render_all_team_stats(entry)
        self.assertIn('Last five completed games', answer)
        self.assertIn('| Games | Wins | Draws | Losses |', answer)
        self.assertIn('| 5 | 3 | 1 | 1 |', answer)
        self.assertIn('cannot guarantee a win', answer)
        self.assertNotIn('5-day', answer)
        entry['arguments']['metric'] = 'recent_goals'
        self.assertIsNone(render_all_team_stats(entry))

    @patch.dict('os.environ',{'OPENROUTER_API_KEY':'fake','OPENROUTER_MODEL':'test:free'})
    @patch('app.chatbot.run_tool')
    @patch('app.chatbot.requests.post')
    @patch('app.chatbot.requests.get')
    def test_form_question_does_not_allow_model_to_rewrite_outcomes(self,get,post,tool):
        get.return_value=Mock(status_code=200)
        get.return_value.json.return_value={'data':{'limit':0}}
        post.return_value=Mock(status_code=200)
        post.return_value.json.return_value={'usage':{},'choices':[{'finish_reason':'tool_calls','message':{'tool_calls':[
            {'id':'1','type':'function','function':{'name':'get_team_stats','arguments':'{"metric":"form","team":"Liverpool","days":5}'}}]}}]}
        tool.side_effect=[dict(tool='get_data_freshness',arguments={},row_count=5,error=False,result={'stale_or_unverified':False}),
            dict(tool='get_team_stats',arguments=dict(metric='form',team='Liverpool',days=5),row_count=1,error=False,
                 result={'rows':[dict(team='Liverpool FC',matches_counted=5,wins=3,draws=1,losses=1,points=10)]})]
        result=ask('Does Liverpool form guarantee a win?')
        self.assertEqual(post.call_count,1)
        self.assertEqual(result['rendered_by'],'verified_sql_table')
        self.assertIn('| 5 | 3 | 1 | 1 |',result['answer'])
        self.assertIn('cannot guarantee a win',result['answer'])

    def test_all_rows_preserved_and_no_model_count(self):
        rows=[dict(team=f'Team {i}',league='Test league',matches_counted=5,wins=i%5,
                   win_percent=i*0.1,goals_scored=i,goals_conceded=2,points=6,
                   points_per_match='1.2',first_match='2026-11-01',last_match='2026-12-01',venue='home') for i in range(192)]
        entry=dict(tool='get_team_stats',arguments=dict(metric='home_away',team='',days=30),error=False,result=dict(rows=rows,max_rows=250))
        answer=render_all_team_stats(entry)
        self.assertIn('All 192 returned rows',answer)
        self.assertIn('| Team 191 |',answer)
        self.assertEqual(len([s for s in answer.splitlines() if s.startswith('| Team ')]),193) # header and data
        self.assertNotIn('250',answer)

    @patch.dict('os.environ',{'OPENROUTER_API_KEY':'fake','OPENROUTER_MODEL':'test:free'})
    @patch('app.chatbot.run_tool')
    @patch('app.chatbot.requests.post')
    @patch('app.chatbot.requests.get')
    def test_large_table_finishes_after_one_model_call(self,get,post,tool):
        get.return_value=Mock(status_code=200)
        get.return_value.json.return_value={'data':{'limit':0}}
        post.return_value=Mock(status_code=200)
        post.return_value.json.return_value={'usage':{},'choices':[{'finish_reason':'tool_calls','message':{'tool_calls':[
            {'id':'1','type':'function','function':{'name':'get_team_stats','arguments':'{"metric":"home_away","team":"","days":30}'}}]}}]}
        tool.side_effect=[dict(tool='get_data_freshness',arguments={},row_count=5,error=False,result={'stale_or_unverified':False}),
                          dict(tool='get_team_stats',arguments=dict(metric='home_away',team='',days=30),row_count=0,error=False,result={'rows':[]})]
        result=ask('Compare all teams home and away')
        self.assertEqual(result['status'],'ok')
        self.assertEqual(post.call_count,1)
        self.assertIn('Missing data is not zero',result['answer'])


if __name__=='__main__':
    unittest.main()
