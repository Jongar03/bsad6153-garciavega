# Billing evidence - December 10, 2026

## Render

User-supplied [billing screenshot](render_billing_2026-12-10.png), inspected December 10, 2026:

- Services: $0.00.
- Pipeline minutes: $0.00.
- Total month to date: $0.00 USD.
- Projected total for December: $0.00 USD.

This verifies displayed month-to-date unbilled charges, not a finalized full-month invoice. The year follows the conversation date; the screenshot explicitly names December but does not show a year. Past invoices, payment-card status and workspace identity are not visible in the crop. User reports free plans for Render, Supabase and the football-data provider; subsequent checks are recorded below.

## Supabase

Assistant directly inspected the signed-in organization's Billing page on December 10, 2026 using read-only browser observation. The page showed:

- Subscription Plan: Free Plan.
- Cost Control: Spend cap is enabled; page states no extra usage charges, with possible unresponsiveness/read-only restrictions above quota.
- Past Invoices: No invoices for this organization yet.
- Payment Methods: No payment methods.
- Credit Balance: $0.00 (prepaid credit, not a charge total).

No Upcoming Invoice section or billing-cycle dates appeared in the inspected page. This verifies the free subscription, enabled cap, absent invoices and absent payment methods; it does not establish a dated paid invoice or measured capacity at 100 users. No account settings were changed.

## football-data.org

User confirmed this is the current football-data provider. User-supplied [account screenshot](football_data_subscription_2026-12-10.png), inspected December 10, 2026, shows Subscription: Free and Paid period valid until: Forever. An X-Tra Packages purchase link is visible; it is not evidence of an active paid add-on. The screenshot verifies the account's free subscription, not invoice history or a separately displayed dollar total. No API token or personal details are present in the retained crop.

## OpenRouter

User-supplied [Activity screenshot](openrouter_activity_2026-12-10.png), inspected December 10, 2026, shows Past 1 Month, GMT+1, total spend $0.00, 108 requests, displayed token volume 703K, cache hit rate 0.0%, and blended $/1M $0.00. The browser's supplied current URL specifies November 10 at 23:00 UTC through December 10 at 22:59:59.999 UTC, corresponding to November 11 through December 10 inclusive in Madrid. Exact dates come from that URL, not from explicit dates printed in the screenshot.

This is account-level displayed activity; the crop does not establish a project/API-key filter. The 108 requests are not 108 real decisions or necessarily 108 chatbot questions: questions and agent runs can involve multiple model calls. Token volume is rounded as displayed, not an exact token count. The dashboard total corroborates saved zero-cost evaluation traces without establishing future availability or capacity at 100 users.

The earlier [Credits screenshot](openrouter_balance_2026-12-10.png) shows $0.00 available pay-as-you-go balance. Purchase history, payment-card status and auto-top-up status are not visible in these screenshots and remain unverified. A zero balance is not treated as proof of zero purchases or absence of a card.
