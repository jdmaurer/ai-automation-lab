# Kettle Creek paperwork intake: one-page runbook

Who this is for: the office person who uses it every day (Jill), and whoever looks after the workflow (in the lab, Josh). All data here is synthetic.

## What runs

| Piece | What it does |
|---|---|
| Kettle Creek - Paperwork Intake (v0.6, published) | Reads each file sent through the paperwork form, checks it with fixed rules, adds new documents to the review sheet, and puts every problem file on the exceptions tab |
| Kettle Creek - Alerts (published) | Emails the alerts inbox when the intake crashes, and on weekdays at 5 PM if something needs attention |
| Kettle Creek review sheet (Google Sheets) | Where a person checks each document before anything is paid or billed. Three tabs: documents, line items, exceptions |

In the lab, n8n runs on Josh's laptop (http://localhost:5678, started with n8n.cmd). If that window is closed, nothing runs. A client would run n8n on a hosted server.

## Every day (Jill)

1. Send each invoice, receipt or work order through the paperwork form. PDF, JPG or PNG.
2. Open the review sheet, documents tab. Check each new row against the paper, and read the reason column: notes like warranty, no charge or bill landlord mean you decide the billing.
3. If a row's status says revision, an earlier version of the same document is already on the sheet. Decide which one is right before approving, and never pay both.
4. When a row is right, type your initials in approved_by and the date in approved_on, like 12/4/26. Office rule: don't pay or bill anything until those two cells are filled.
5. Open the exceptions tab. Each row is a file the workflow could not finish, with the reason. Math that doesn't add up, an unknown sender or a missing field: fix it by hand or ask the sender for a corrected copy. AI failure or held by the daily limit: send the file again later. Statements and packing slips: nothing to enter, just file the paper. Then type your initials in handled_by and the date in handled_on.
6. A blank approved_by or handled_by means nobody has dealt with that row yet.

The workflow only adds rows at the bottom. It never changes a row that is already there, so your approvals stay put.

## What each email means

| Email | What happened | What to do |
|---|---|---|
| "the workflow crashed" | A run stopped partway. That file may not be in the log or the sheet. | Open the run named in the email (n8n, Executions). Fix the cause, then ask for the file again. If the crash came after the document was saved, add its row to the sheet by hand from the kc documents table. |
| "files need attention": could not be read by the AI service | The AI service failed three times (down, rate limit or bad key). | Check the service and the key. When it's back, send the files again. |
| "files need attention": held by the daily reading limit | More than 200 files went to the AI today. | Find out why (a flood or a loop). Send the held files again tomorrow; they will be read normally. |
| "no files today" | Nothing arrived on a weekday. | If paperwork was sent, check that n8n is running and the form opens. |

## Spending limits

- Inside the workflow: at most 200 AI reads a day. Change the number in the Prepare file step.
- At the AI companies: once a client is on a paid plan, also set each company's monthly dollar cap. Groq: Settings, Billing, Limits. Gemini: Google AI Studio, Spend tab. Both notice spending 10 to 15 minutes late, which is why the workflow's own limit comes first.
- Before real paperwork goes through: Gemini must be on its paid tier (a Google Cloud project with billing turned on). On the free tier, Google may use and human-review what is sent, and its terms say not to send personal or confidential information. On the paid tier, Google doesn't use it to improve its products, but keeps it for a limited time to check for abuse. Groq doesn't train on what is sent, on any tier, and Kettle Creek owns it. Groq may keep troubleshooting copies for up to 30 days; turn on Zero Data Retention in Groq's Data Controls to stop that, and check that it shows as on.

## Connections and keys

Keys live in n8n's credential store, never in the workflow: Groq account, Google Gemini (PaLM) Api account, Gmail SMTP - alerts (an app password), Google Sheets - Kettle Creek Lab.

Lab only: the Google Sheets connection uses an app in testing mode, and Google ends its sign-in after 7 days. Once a week, open that credential in n8n and click Sign in with Google again. A client's own Google Workspace app (internal) doesn't have this limit.

For a Microsoft client: swap the three "add to sheet" steps for Excel 365 Append on a workbook in their OneDrive. Nothing else changes.

## Turn it off or roll back

- Off: in n8n, unpublish Paperwork Intake. Files sent to the form are refused until it's published again.
- Roll back: n8n keeps every published version (v0.3, v0.4, v0.5). Restore the last good one and publish it.

## 30-day check

After 30 days, ask: did every row in the review sheet get an approval, and how many did Jill have to correct before approving?

Every row approved means the human check is a real habit. Few corrections means the reading can be trusted. Many corrections, or blank approvals, means the workflow is adding work instead of saving it.
