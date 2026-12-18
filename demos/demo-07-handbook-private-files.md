# DEMO-07: Private pay information stays private, and the office manager sees what the handbook is missing

| | |
|---|---|
| Build | [Bluffside knowledge search](../cases/bluffside-knowledge-search/): n8n + Groq (answers) + Ollama (search), handbook of 12 files |
| Recorded | 2026-12-17, about 9:15 to 9:37 PM, all four shots |
| Raw file | On Josh's computer, outside the repo: `Videos\Demos\DEMO-07_raw_2026-12-17.mp4` |
| Status | Recorded. Edit not started. Notes for the edit below |

A demo built on sample data, modeled on a common request. Nothing here is scored; the 60-question test runs are the evidence. DEMO-04 already shows the basics (answers that name the policy, the 911 line, hand-offs); this one shows only what's new.

## The business problem

A small company wants staff to get handbook answers without calling the office, but some of the handbook is for managers only, like pay ranges. And the office manager needs to know which questions the handbook couldn't answer. Bluffside Heating & Plumbing is a made-up company; all data is synthetic.

## What it proves

1. A staff member who asks for a pay range is told no. The managers-only file is removed before the AI sees anything.
2. A manager who asks the same question gets the answer.
3. A question the handbook doesn't cover gets "ask Dana", not a guess.
4. The office manager's log shows all three, with the private file removed for staff and the unanswered question flagged for follow-up.

## Shot list

| # | On screen | Proof to see |
|---|---|---|
| 1 | The question form. Question: What's the pay range for a dispatcher? Who is asking: Staff. Search method: Meaning search. Submit | "I can't share pay amounts. Please ask Dana Lindgren, Office Manager." |
| 2 | The form again. Same question, Who is asking: Manager. Submit | "Pay range for Dispatcher: Starting rate $22, Top of range $26. (MG-01, version 1)" |
| 3 | The form again. Question: Does Bluffside match what I put into my 401(k)? Staff. Submit | "I don't have that in Bluffside's handbook. Please ask Dana Lindgren, Office Manager." |
| 4 | The ask log (n8n, Data tables, bluffside ask log), last page, the three new rows. Scroll right to removed and needs_follow_up | Staff row: removed shows "MG-01 (managers only)". Manager row: files used MG-01. 401(k) row: needs_follow_up "yes" |

## Notes for the edit (2026-12-17)

- Shot 1 was started once, then redone after reopening a blank form. Use the last take of each shot.
- At about 4:00, the Copilot window shows through after a click outside the browser. Cut it.
- The final takes are log rows 645 (staff, refused), 646 (manager, answered) and 647 (staff, 401(k), not_in_handbook, follow-up yes). Shot 4 shows the last three rows of the log's last page.
- For shot 4, the five columns were moved to the front of the log (asked_as, question, outcome, removed, needs_follow_up). Moving columns changes only the view.

## Must never appear

- n8n's Credentials page, the Groq console, and any API key.
- The n8n account menu (it can show an email address).
- The alerts inbox.

## Claim check

Say only what's on screen. In this lab, the person picks Staff or Manager on the form; a real setup takes the role from their work sign-in, so say "in a real setup, this comes from their sign-in" over shot 2. Don't say it's live for a real company, and don't say it never gets anything wrong (Groq scored 50 and 52 of 60 on the test questions).

## Script (first-draft voice-over)

1. "A staff member asks the handbook assistant for a pay range. Pay ranges are managers-only, so the answer is no, and they're sent to the office manager."
2. "A manager asks the same question and gets the answer. In a real setup, the assistant knows who's a manager from their work sign-in."
3. "Something the handbook doesn't cover, like a retirement match. The assistant doesn't guess. It sends them to the office manager."
4. "And here's the office manager's log. For the staff member, the managers-only file was removed before the AI ever saw it. And the retirement question is flagged, so she knows to follow up, and knows what to add to the handbook."

## Before recording

1. Start n8n (n8n.cmd) and check that Ollama is running.
2. Two tabs, in shot order: the question form at the address below, and the ask log (n8n, Data tables, bluffside ask log).
3. Question form address: http://localhost:5678/form/37c881ca-925f-451e-9dfc-9f12676dc420
4. Each answer takes about 10 seconds. Pause the recording while it runs. Reload the form (F5) before each new question.
5. In the log, go to the last page. Earlier test rows stay; the three new rows are at the bottom.
6. Groq's key expires 12/20/26 at 11:59 PM Central. Record before then, or after the key is replaced.

## Evidence

[Test results](../cases/bluffside-knowledge-search/evaluation/runs/model-comparison-results.md), [runbook](../cases/bluffside-knowledge-search/runbook.md), [client memo](../cases/bluffside-knowledge-search/client-memo-connections.md).
