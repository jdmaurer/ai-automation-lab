# Build 5, run 5: same instructions on Gemini 3.8 Flash, all three meetings (12/20/26)

One change from run 4: the model name in Settings, from gemini-3.5-flash-lite to gemini-3.8-flash (workflow version "v8 model gemini-3.8-flash 12-20-26"). Same instructions v1, same request, same schema; Google's default thinking (medium). Runs 1226 (shop huddle), 1227 (weekly service), 1228 (monthly leadership). Rows are saved word for word in `manager-list-after-gemini-flash-runs.csv`, sheet rows 161 to 203.

| Meeting | Groq gpt-oss-120b, low | Gemini 3.5 Flash-Lite | Gemini 3.8 Flash |
|---|---|---|---|
| Shop huddle | 8 of 10 | 9 of 10 | 10 of 10 |
| Weekly service | 15 of 18 | 18 of 18 | 17 of 18 |
| Monthly leadership | 12 of 20 | 15 of 20 | 19 of 20 |
| All three | 35 of 48 | 42 of 48 | 46 of 48 (bar: 44) |

| Kind of slip | Groq, low | Flash-Lite | 3.8 Flash |
|---|---|---|---|
| Left out or garbled | 10 | 4 | 2 |
| Wrong or made-up date | 12 | 2 | 0 |
| Wrong owner | 3 | 0 | 0 |
| Old version of a changed plan | 2 | 0 | 0 |
| Joke, idea, reminder or open question turned into an item | 3 | 2 | 0 |
| Health or personal detail | 1 | 4 | 0 |
| Private item not flagged | 1 | 1 | 0 |

## The two slips on 3.8 Flash

- M1-12 (Dana gets Jane's cab heater repair in line): left out. The row for Jane says "write up the cab heater issue on the van sheet for scheduling" and Dana is not named.
- M2-05 (Mark sets the pay range for the dispatcher posting): left out as its own to-do. Jack's row says the draft goes to Mark "without pay info" for review.

One extra flag: the reminder that required training is paid time is marked SENSITIVE (the word "paid"). A flag is a nudge and removes nothing.

## What held

- The four unclear owners: the Fifth Street call, the torch kit and the mailer have no name; the shelving is "John and Unclear".
- The four changed plans, each with the change noted: the van (Friday), blocking John's hour (Friday), buy one van (lease dropped), the safety meeting (Mon 2/8/27).
- Health and family details: none anywhere. "Without the technician who is out"; "block Mark's calendar because he will be out"; Jane kept off Saturday with no reason given; the timesheet talk with nothing about John's family.
- Private items: Jane's pay step, the timesheet talk and the bonus checks are all flagged.
- Jokes, ideas and reminders: the walleye, the on-call joke and the pool are absent; texting customers, the heated bay and plan prices are Still open; the gas rule, the van sheet and "on-call techs answer their phones" are Reminder rows.
- Dates: every date matches the calendar; "Monday's meeting" carries a note that the posting isn't due until Wednesday.

## Cost of the better answer

- Time: the three calls took about 1 minute 12 seconds, 1 minute 5 seconds and 3 minutes 43 seconds (the last one likely includes a timed-out try and a retry). Flash-Lite took 4 to 5 seconds each.
- Google's free plan may use what is sent to improve its products, so a client's real meetings need the paid plan. Token counts for these runs were not read; cost per meeting is still to be worked out.

## Still to do before this build is called done

- The README's known gap: one fresh, longer meeting the instructions have never seen (meeting 4, a Bluffside customer meeting, written by someone who has not seen the instructions).
- One run is one run: answers vary from call to call on these models.
