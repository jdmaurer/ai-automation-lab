# Bluffside Meeting Actions: from transcript to a reviewed task list (n8n)

Status (12/20/26): working prototype in a self-hosted n8n lab, with synthetic data. On a test with its answers set in advance, it found 46 of 48 items, against a pass bar of 44 that I set before the first run. On a longer meeting it had never seen, a customer meeting, it found 22 of 22. Nothing is sent to anyone automatically. It is not production-ready, and I don't claim it is.

All examples use Bluffside Heating & Plumbing, a fictitious home-services contractor.

## The problem

In a small company, decisions and to-dos get made in meetings and then lost. Somebody has to turn the talk into a list: who does what, by when. That takes time, and it's easy to miss a job, get a date wrong, or write down something that shouldn't be shared, like what someone is paid or a remark about one person's work.

The manager needs a list to check, not a list that goes straight to the team. And the team needs to see only what the manager approves.

## What I built

An n8n workflow, plus two Google Sheets:

1. A form takes one meeting's date and transcript.
2. Code builds the AI request. It works out the meeting's weekday and hands the AI a calendar, so the AI looks dates up instead of doing date math.
3. An AI (Google's Gemini 3.8 Flash) lists every decision, to-do, open question and reminder, one row each: what, owner, due date, what to check, and a SENSITIVE flag for pay, performance, or anything said to keep quiet. Its instructions come from a meeting-notes prompt I tested first in Copilot and ChatGPT. The AI must answer in a fixed structure.
4. Code checks the answer before anything is written. A cut-off or unreadable answer writes nothing and emails the alerts inbox. A due date whose weekday is wrong gets a note in its row.
5. The rows go to the manager's sheet. For each one the manager picks Team list, Manager only or Drop, and later marks to-dos Done.
6. The team gets its own file. One formula pulls in only the Team list rows: meeting, type, what, owner, due date and done. Staff never see the manager's sheet.
7. If the workflow crashes partway, a separate alerts workflow emails the run and the step where it stopped.

For customer meetings there's a second piece: a version of the meeting-notes prompt that writes a recap to send the customer. It keeps private items and jobs nobody took out of the part that gets sent, and lists them for the sender instead.

I built it with AI assistants (Claude and ChatGPT). I made the design decisions, chose between the options, and approved every answer in the test keys.

Estimated running cost: about 5 to 6 cents a meeting on Gemini's paid plan (prices through 12/31/26), about 11 cents from 1/1/27, when Google's price doubles. That's from one 34-minute meeting, thinking included. The lab runs on the free plan, which Google may use to improve its products, so real meetings need the paid plan.

## How I tested it

Before the first run I approved a 48-item answer key for three synthetic staff meetings, set the pass bar at 44 of 48, and froze both. The meetings are full of traps: a job nobody takes, a plan that changes partway through, small talk mixed in with real work, a pay item, someone's family health news, and one in-person meeting with no speaker names. Before testing, I worked through where the AI was likely to slip, so the results could prove those guesses right or wrong. I kept the instructions the same throughout and changed one thing at a time.

| Run | What changed | Score |
|---|---|---|
| 1 | Groq (gpt-oss-120b), low thinking | 35 of 48 |
| 2 and 3 | Groq, medium thinking, then a calendar (shop huddle only) | 9 of 10 both times; dates still wrong |
| 4 | Switched to Gemini 3.5 Flash-Lite | 42 of 48 |
| 5 | Gemini 3.8 Flash | 46 of 48 (pass) |

The first run missed 10 of the 48 items, got 12 dates wrong, named the wrong owner 3 times, and wrote down 1 health or personal detail. The final run made none of those mistakes; its only two misses were small follow-up steps that got folded into a related row. The truck repair and the job posting are on the list, but Dana's step (booking the repair) and Mark's step (setting the pay for the posting) don't have rows of their own, so the manager would need to add them.

The test meetings were shorter than real ones (6 to 17 minutes), so I added a fourth: a 34-minute customer meeting written by ChatGPT, which planted 22 items. Its correct answers were fixed before the run and never changed afterward. The workflow found 22 of 22. The customer-recap prompt also scored 22 of 22 in each of five runs: two in ChatGPT, two in Copilot and one in Gemini. In the Gemini app, the recap prompt was the least careful with private items: it left one job nobody took in the part that gets sent, and it dropped the remark about one person's work instead of listing it for the sender.

I also tested the pieces around the AI: the team file shows exactly the rows marked Team list and nothing private, and a changed choice shows up on reload. When I made the workflow crash on purpose, the alert email went out, nothing was written to the sheet, and no AI call was made.

## What I learned

- Check the model before rewriting the instructions. Groq kept getting dates wrong. Raising its thinking level didn't fix it, and neither did handing it a calendar: it wrote the same wrong date three runs in a row. Switching to Gemini, with the same instructions word for word, fixed the dates and most of the other slips.
- A privacy design has to survive how people actually share files. The first version had two tabs in one Google Sheet, a manager list and an everybody list. Checking the instructions from the manager's point of view showed that anyone who can open a Google Sheet can open every tab, so sharing the everybody list would have exposed the private rows. The team now gets a separate file that pulls in only the approved rows, and they get it as viewers only. Editors could rewrite the formula to pull everything.
- Notes for a team aren't safe to send a customer. The same meeting-notes prompt got every item right on the customer meeting but left a remark about one technician's paperwork, and a building sale the customer asked to keep quiet, in the part that gets sent. The flags were there, at the bottom. A customer version keeps those items out of the sent part entirely and lists them for the sender.

## Known limits

Synthetic meetings only: four of them, and the customer meeting's transcript is tidier than a real one. Answers vary a little from run to run. There's no duplicate check, so submitting a meeting twice adds its rows twice. The team file keeps old rows until the manager drops them. The customer-recap prompt named an owner for a job nobody took in 2 of 5 runs. The customer meeting was written by ChatGPT, and two of the three apps I tested the recap prompt in (ChatGPT and Copilot) often run on the same company's AI, so those results are less independent than they look. The lab runs n8n on a laptop; a client would need a hosted server and Gemini's paid plan.

## Details

- [Runbook](runbook.md): the manager's steps, what each screen and email means, slips to check first, data and cost, and how to turn it off or roll back
- [Workflow files](n8n/): the n8n workflows, the builder that makes them, and the [AI's instructions](n8n/instructions-v1.txt)
- [Frozen test set and scoring rules](test-set/README.md), [answer key](test-set/answer-key-v1.md) and [meeting 4](test-set-meeting-4/README.md)
- Run records: [Groq](n8n/runs/instructions-v1/run-log.md), [Gemini 3.5 Flash-Lite](n8n/runs/gemini-flash-lite/run-log.md), [Gemini 3.8 Flash](n8n/runs/gemini-flash/run-log.md), [meeting 4](n8n/runs/gemini-flash-meeting-4/run-log.md), [team file](n8n/runs/team-file/run-log.md), [failure alert](n8n/runs/failure-alert/run-log.md)
- [Meeting-notes prompt versions](quick-win/prompt-versions.md) and the [customer version's runs](quick-win/runs/customer-v1/run-log.md)
