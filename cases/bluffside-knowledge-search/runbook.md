# Bluffside handbook assistant: one-page runbook

Who this is for: Dana Lindgren, Office Manager, who reviews what staff ask, and the workflow maintainer, who keeps it running. Bluffside is a fictitious company and all data here is synthetic.

## What runs

| Piece | What it does |
|---|---|
| Bluffside - Question form | Where staff type a question and pick who they are |
| Bluffside - Ask the handbook | Checks for an emergency first, removes files the person may not see, finds the right handbook sections, asks the AI, checks the answer, and logs it |
| Bluffside - Load handbook | Rebuilds the search index from the handbook files. Run it after any handbook change |
| bluffside ask log (n8n data table) | Every question, who asked, the answer, the files used, and whether it needs follow-up |
| Bluffside - Alerts (published) | Emails the alerts inbox if Ask the handbook, Question form or Meeting actions crashes |

Two things must be running: n8n, and Ollama, which powers the search. If either is off, questions fail.

## Every week (Dana)

1. Open the ask log in n8n (Data tables, bluffside ask log) and filter needs_follow_up to yes. These are questions the assistant handed to you, couldn't find in the handbook, or failed on.
2. For each one, answer the person yourself if nobody has yet.
3. If the handbook should have covered it, note the topic. That list shows what the handbook is missing.
4. During the pilot, also read five answers marked "answered." A wrong answer that sounds confident never reaches the follow-up list, so this is the only way to catch one. If one is wrong, note the question and tell the workflow maintainer. After the pilot, once a month is enough.

## What each answer type means

| Outcome in the log | What happened | What to do |
|---|---|---|
| answered | The handbook covered it | Spot-check a few (step 4 above) |
| not_in_handbook | No handbook section answered it | Answer the person; add the topic to the gaps list |
| handed_off | The assistant sent them to you | Answer the person |
| refused | It declined, for example a pay or price question from staff | Nothing, unless the person follows up |
| emergency | It gave the 911 safety line | Check that the person is OK. Nobody is alerted at the time; the log is the only record |
| error | The AI service failed; the person was told to ask you | Answer the person; tell the workflow maintainer if it repeats |

## If the crash email arrives

The email names the workflow, the run and the step where it stopped. The person who asked got no answer, and the question may be missing from the log. First check that n8n and Ollama are running, then open the run (n8n, Executions) and fix the cause. There is no email for a quiet day: no questions isn't a problem for this assistant.

A crash email about Bluffside - Meeting actions is covered in that workflow's runbook.

## Changing the handbook

Edit the file in the handbook folder, keeping its label table at the top. Mark a replaced version as replaced rather than deleting it. Then run Load handbook. Managers-only files must keep the managers-only label: that label is what keeps them away from staff.

## Keys and limits

- The AI key lives in n8n's credential store ("Groq account"), never in the workflow. When the key is replaced, update it there.
- Questions over 1,000 characters are cut short.
- There is no daily limit on AI calls inside the workflow; at about a tenth of a cent a question, Groq's own monthly dollar cap is enough (Settings, Billing, Limits), once on a paid plan.

## Turn it off or roll back

- Off: in n8n, unpublish Question form. Staff can't ask until it's published again.
- Roll back: n8n keeps every published version of Ask the handbook. Restore the last good one and publish it.
- Who can see the log: it holds staff questions, so only Dana and the workflow maintainer should have access to n8n.
- Delete the data: delete the rows in the ask log (or the whole table) and the run history (n8n, Executions). Questions already sent to the AI service can't be deleted from our side.

## 30-day check

After 30 days, Dana and the owner ask: of the questions staff asked, how many were answered from the handbook, and were the spot-checked answers right? Then: what does the gaps list say the handbook is missing?

Mostly answered and right means the assistant saves Dana time. Many hand-offs on topics the handbook covers means search is missing things (a fix has been checked and can be turned on). A long gaps list means the handbook needs work before the assistant can help much.

## Lab setup

In this lab, the workflow maintainer is Josh, and everything runs on his laptop: n8n at http://localhost:5678 and Ollama. The handbook folder is C:\Users\joshu\.n8n-files\bluffside\handbook. The Question form is published (12/17/26, for DEMO-07), reachable only on that laptop. A client pilot would use a hosted setup with a published form and staff sign-in (see the client memo).
