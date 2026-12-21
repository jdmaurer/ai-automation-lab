# Bluffside meeting actions: one-page runbook

Who this is for: the manager who pastes in a meeting and decides what goes on the team's list, and the workflow maintainer, who keeps it running. Bluffside is a fictitious company and all data here is synthetic.

## What runs

| Piece | What it does |
|---|---|
| Bluffside - Meeting actions (v9, published) | A form takes one meeting's date and transcript. The AI lists every decision, to-do, open question and reminder, one row each. Code checks the answer, then adds the rows to the manager list. Nothing goes to staff |
| Bluffside meeting actions (lab), a Google Sheet | The manager's file. Manager list tab: every row. Team preview tab: what the team's file will show. Never share this file with staff |
| Bluffside team list (lab), a Google Sheet | The team's file. Shows only the rows the manager marked Team list (meeting, type, what, owner, due, done), pulled in by a formula. Staff get this one, as viewers only |
| Failure emails | Two kinds go to the alerts inbox. "Bluffside meeting list: a meeting was not added" when the AI's answer couldn't be used; nothing was written. "Bluffside meeting actions crashed" when the workflow stopped partway; sent by Bluffside - Alerts, with the run and the step where it stopped |
| Customer notes prompt (outside n8n) | For a meeting with a customer: paste it into Copilot, ChatGPT or Gemini to get notes ready to send. See "Customer meetings" below |

## Once, at the start (manager)

1. Bookmark the form address the maintainer gives you.
2. Share the team's file with staff: Share, add their emails, set them to Viewer. Never Editor, and never share the manager's file.

## After each meeting (manager)

1. Open the form, pick the meeting date, paste the whole transcript, submit. It usually takes 1 to 4 minutes; leave the page open until it finishes. Submit each meeting once.
2. The page says how many rows were added, how many have an unclear owner, how many are flagged SENSITIVE and how many have a date to fix.
3. Open the manager's file, Manager list tab. Read the "Check before you choose" column first: it says what to fix or confirm in that row.
4. For each row, pick in "Your choice": Team list, Manager only or Drop. Rows with no choice stay off the team's file. Before you pick Team list, replace any "Unclear" owner or "No date said" with a name and a date, right in the row. The team's file picks up the change when it's opened or reloaded (about 30 seconds in testing).
5. When a to-do is finished, pick Done. It shows as Done on the team's file too.

The workflow only adds rows at the bottom. It never changes a row that is already there, so your choices stay put.

## Check these first

Mistakes from testing, most likely first:

- A to-do left out, or folded into someone else's row. With the AI it uses now (Google's Gemini 3.8 Flash), 2 of 70 items across four test meetings went missing this way. Skim the meeting for anything you asked someone to do.
- A SENSITIVE flag in the wrong place. It is a nudge only and hides nothing. In testing it once landed on a harmless reminder (training is paid time). Pay, one person's performance, and anything said to keep quiet usually belong in Manager only or Drop.
- A date. Code checks that a date's weekday is right and says so in the check column, but it can't check that it's the day that was said. The current setup got every date right in testing; an earlier setup got 12 wrong.
- An owner named for a job nobody took. The current setup marked these Unclear every time in testing, but an earlier setup and the customer notes prompt both guessed names.

## What each screen and email means

| You see | What happened | What to do |
|---|---|---|
| "Added to the manager list" | The rows are on the sheet | Steps 3 to 5 above |
| "Nothing was added", and an email to the alerts inbox | The AI failed, found nothing to list, or its answer was cut off or couldn't be read. Nothing was written | Try again in a few minutes. If it fails again, the maintainer opens the run named in the email (n8n, Executions) |
| A "Problem submitting response" page | The workflow stopped partway. In the lab, the usual cause is an expired Google Sheets sign-in (see Connections). The maintainer gets a crash email naming the run and the step where it stopped | Look at the bottom of the manager list before submitting again: the rows may already be there. The maintainer opens the run named in the email (n8n, Executions) |
| The page is still waiting after 10 minutes | n8n may have stopped mid-run. No email is sent for this | Maintainer: check that n8n is running. Then look at the bottom of the manager list before submitting again |
| The form won't open | n8n isn't running, or the form address changed | Maintainer: start n8n, or send the current address |

## Customer meetings

The steps above work for customer meetings too. To also send the customer a recap, use the customer notes prompt. The maintainer gives it to you.

1. Open Copilot, ChatGPT or Gemini with your company's work account, not a personal one. The meeting goes to that app.
2. Paste the whole prompt into the chat box. Don't send it yet. Its last three lines are empty labels:

```
Our company:
Meeting date:
Transcript:
```

3. Fill them in, so the end of your message looks like this. Your company's name goes on the first line, the meeting date on the second, and the whole transcript goes on the lines under Transcript:

```
Our company: Bluffside Heating & Plumbing
Meeting date: Tue 1/26/27
Transcript:
0:00:04  Mark Halvorsen
Morning. Rachel, can you hear us?
(...the rest of the transcript...)
```

4. Send it. The app writes notes for the customer. At the bottom is a part marked FOR YOU ONLY.
5. Read the FOR YOU ONLY part. It lists anything private, and any job nobody took, that was kept out of the notes. In testing, Gemini sometimes missed one, so also skim the notes above it.
6. Check every name on our side. In testing, it named someone for a job nobody took in 2 of 5 runs.
7. Delete the FOR YOU ONLY line and everything below it, then send the rest to the customer.

## Limits

- Share only the team's file, and only as Viewer. Anyone who can open the manager's file can open every tab, private rows included. And anyone who can edit the team's file can change its formula to pull the whole manager's file.
- There is no duplicate check: submitting the same meeting twice adds every row twice. Delete the copies by hand.
- Don't type in the team's file or on the Team preview tab. Both are filled by a formula, and typing there breaks it.
- The team's file keeps every Team list row from every meeting, finished ones included. To take an old row off it, change that row's choice to Drop.
- One meeting per submit. Answers vary a little from run to run.
- Checked on four synthetic meetings: three staff meetings (46 of 48 items) and one with a customer (22 of 22). Real transcripts are messier.

## Data and cost

- Every transcript goes to an outside AI (Google, or Groq if the backup is switched on), including anything said about pay or a person's work. The lab uses Gemini's free plan, which costs nothing, and Google may use and human-review what is sent. Before any real meeting goes through, Gemini must be on its paid plan (a Google Cloud project with billing on), where Google doesn't use it to improve its products.
- Cost on the paid plan, from the 34-minute test meeting: about 5 to 6 cents a meeting through 12/31/26, about 11 cents from 1/1/27, when Google's price doubles. Set a monthly dollar cap in Google AI Studio.

## Connections and keys

Keys and sign-ins live in n8n's credential store, never in the workflow: Google Gemini(PaLM) Api account, Groq account (backup), Google Sheets - Kettle Creek Lab (one Google connection shared by the lab's cases), Gmail SMTP - alerts.

The AI is chosen in the workflow's Settings step: a model name starting with "gemini" uses Gemini; any other name uses Groq. Groq scored 35 of 48 on the staff meetings, below the release bar of 44, so it is a backup only.

Lab only: Google ends the Sheets sign-in after 7 days. It was last renewed 12/19/26, so it is due again by 12/26/26: open that credential in n8n and sign in with Google again.

## Turn it off, roll back, access, delete

- Off: in n8n, unpublish Meeting actions. The form stops working until it's published again.
- Roll back: n8n keeps every published version (v1 to v9). Restore the last good one and publish it.
- Who can see what: n8n's run history holds every transcript, so only the manager and the maintainer should have access to n8n and to the manager's file.
- Delete: delete rows in the manager's file (they leave the team's file too) and the run history (n8n, Executions), which also holds the transcripts. Transcripts already sent to the AI service can't be deleted from our side.

## 30-day check

After 30 days, ask: of the rows the manager reviewed, how many needed fixing before Team list, and did anyone find a to-do that never made the list?

Few fixes and nothing missing means the list can be trusted with a quick read. Missing to-dos means the manager has to skim every meeting anyway, and the time saved is smaller than it looks.

## Lab setup

The workflow maintainer is Josh. n8n runs on his laptop at http://localhost:5678, started with n8n.cmd; if that window is closed, nothing runs. The form address changes whenever the workflow is replaced from a file, so take it from the Meeting form step. Failure emails go to jdmaurerlabsalerts@gmail.com. The team's file was made once by "Bluffside - Team file setup (one-off)"; its formula is QUERY over IMPORTRANGE of the Manager list, connected with Google's one-time "Allow access" (12/20/26). A client would run n8n on a hosted server. The workflow's error setting points to Bluffside - Alerts. Pasting the workflow's steps in from a file doesn't bring this setting along, so set it again after any replace: workflow menu, Settings, Error Workflow.
