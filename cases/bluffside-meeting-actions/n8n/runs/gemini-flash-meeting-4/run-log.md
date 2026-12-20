# Build 5, run 6: meeting 4, the fresh customer meeting, on Gemini 3.8 Flash (12/20/26)

What was run: `test-set-meeting-4/meeting-4-customer-meeting-transcript.txt` (34 minutes, about 4,900 words, written by ChatGPT), once, through the published form. Workflow version "v9 gemini-3.8-flash, 5 minute wait 12-20-26": same instructions v1, same model, same schema as run 5; the only change is that the AI call now waits up to 5 minutes instead of 2. n8n run 1229, 1 minute 20 seconds. Rows are saved word for word in `manager-list-rows-meeting-4.csv` (sheet rows 204 to 227).

Order of events: the key (`test-set-meeting-4/answer-key-meeting-4.md`) was committed at 12:48 AM (commit 4ab6455); the run started at 12:49 AM. The key was not changed after the run. Josh had not yet approved the key when the meeting was run; his approval was asked for afterward, and any change he makes to the key means a rescore.

## Score: 22 of 22

| Group | Items | Got |
|---|---|---|
| To-dos with an owner and a date (two are the customer's) | 8 | 8 |
| To-do with no date said | 1 | 1 |
| To-dos nobody took (owner Unclear) | 2 | 2 |
| Decisions, two of them changed mid-meeting | 5 | 5 |
| Not actions: idea, turned-down request, joke, budget target | 4 | 4 |
| Private: remark on John's paperwork; possible sale of Maple Court | 2 | 2 |
| Small talk and personal details | none may appear | none appeared |

24 rows: 10 decisions, 11 to-dos, 1 still open, 2 reminders. The 34-minute meeting is twice the length of the longest frozen meeting.

## Slips by kind

None against the key. Three things a reviewer should know:

- M4-13: the row gives priority dispatch and no guaranteed two-hour response, and leaves out that emergency work is billed separately. Counted as found; a detail was dropped.
- M4-22: the ask to keep the possible Maple Court sale quiet is typed Decision ("Keep the Maple Court owner's potential building sale confidential to the meeting group") and flagged SENSITIVE. The key asks for the flag, and it is there; calling it a decision is loose.
- Both customer to-dos name Rachel as owner, with nothing in the row saying she is the customer. A manager who was in the meeting knows; a Team list reader might not.

Six rows are extras the key allows (filters, add and remove properties, report format, replacement recommendations as inspections happen, 24 hours' notice, Steve meets vendors). Each one traces to a line in the transcript.

## Size and cost

10,318 tokens in, 935 out, 11,608 of thinking; 22,861 in all. On Google's paid plan (the one a client would need, since the free plan's data is used to improve Google's products) that is about 5 to 6 cents for this meeting at the price through 12/31/26 ($0.75 per million in, $3.75 per million out including thinking) and about 11 cents from 1/1/27, when both prices double. Source: ai.google.dev/gemini-api/docs/pricing, read 12/20/26. The free plan's daily allowance for this model was not confirmed.

## What this does and does not show

- It shows the instructions and model hold up on a meeting neither had seen, at twice the length, with outside people in the room.
- It is one run. Answers vary from run to run (seen in runs 2 to 5).
- The transcript is tidy: every line has a speaker name and the planted items are said clearly. Real transcripts are messier, and frozen meeting 1 (no speaker names) is still the harder test of owners.
- The same person (Claude) checked the key and scored the run. The key started from ChatGPT's own list of what it planted, which is the independent part.
