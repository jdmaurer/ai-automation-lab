# Failure alert test (12/20/26, about 4:15 PM)

Why: until now, if Bluffside - Meeting actions crashed partway, nobody was told (the runbook said so). The workflow's own failure email only covers AI failures it catches; a crash anywhere else (most likely in the lab: an expired Google Sheets sign-in when rows are added) went unreported, and the manager could submit the meeting again and double its rows.

What changed:
- Bluffside - Alerts (the crash emailer for the handbook assistant), republished as "names meeting actions too 12-20-26". Its first step is renamed "A Bluffside workflow crashed", and the email now picks its wording by which workflow failed. For the handbook workflows the wording is word for word what it was (checked offline against the old code). Files: cases/bluffside-knowledge-search/n8n/alerts.json and alerts_crash_text.js.
- Bluffside - Meeting actions, workflow settings: Error workflow set to Bluffside - Alerts. Nothing else changed. (Workflow settings aren't carried when a workflow is pasted from a file, so this is set in n8n by hand; redo it after any replace from meeting-actions.json.)

Test: one form submit with a date that isn't a date ("not-a-date"). The first code step refuses it, so the run stops before any AI call or sheet write. Pre-run table shown to Josh before the run.

| Check | Expected | Result |
|---|---|---|
| Form page | An error, not "Added" | "Problem submitting response" |
| Meeting actions run | Failed at Build the AI request | Run 1234, error in 119 ms, stopped at Build the AI request |
| Alerts run | Runs on its own; email step succeeds | Run 1235, succeeded in 2 s |
| Subject | Bluffside meeting actions crashed: Bluffside - Meeting actions | Same |
| First line | The Bluffside meeting actions workflow stopped with an error | Same, with the time (Sun Dec 20, 4:13 PM Central) |
| Body | Run, step, error, link to the run, and the meeting lines | All there: run 1234, Build the AI request, "The meeting date is not a date: not-a-date", the link, and the two meeting lines |
| Manager list | No new rows | None (227 rows, as before) |
| AI usage | None | None |

Not checked: the email arriving in the alerts inbox itself. The send step reported success.

The email, word for word:

```
Subject: Bluffside meeting actions crashed: Bluffside - Meeting actions

The Bluffside meeting actions workflow stopped with an error (Sun Dec 20, 4:13 PM Central).

Workflow: Bluffside - Meeting actions
Run: 1234
Stopped at: Build the AI request
Error: The meeting date is not a date: not-a-date [line 7]
Open the run: http://localhost:5678/workflow/uydBz1gKu9NLnznf/executions/1234

What it means: a meeting may be only partly added to the manager list, or not added at all, and the manager may not know.
First checks: is n8n running, and is the Google Sheets sign-in still good (in the lab it ends every 7 days)? Then open the run. Before that meeting is submitted again, look at the bottom of the manager list: its rows may already be there.
```
