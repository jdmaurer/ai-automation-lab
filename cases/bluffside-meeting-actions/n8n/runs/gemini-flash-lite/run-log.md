# Build 5, run 4: same instructions on Gemini 3.5 Flash-Lite, all three meetings (12/20/26)

Josh's question after runs 1 to 3: could it be the model? Same instructions v1 and the same request (meeting date, calendar, transcript), sent to Gemini 3.5 Flash-Lite instead of Groq gpt-oss-120b. Temperature 0, Google's default thinking, answer shape fixed by a schema. Workflow version "v7 Gemini schema field order 12-20-26", runs 1223 (shop huddle), 1224 (weekly service), 1225 (monthly leadership). Rows are saved word for word in `manager-list-after-gemini-runs.csv`, sheet rows 115 to 160.

| Meeting | Groq, low (run 1) | Gemini Flash-Lite (run 4) |
|---|---|---|
| Shop huddle | 8 of 10 | 9 of 10 |
| Weekly service | 15 of 18 | 18 of 18 |
| Monthly leadership | 12 of 20 | 15 of 20 |
| All three | 35 of 48 | 42 of 48 (bar: 44) |

## Slips by kind, Gemini

| Kind | Groq, low | Gemini Flash-Lite |
|---|---|---|
| Left out or garbled | 10 | 4 |
| Wrong or made-up date | 12 | 2 |
| Wrong owner | 3 | 0 |
| Old version of a changed plan | 2 | 0 |
| Joke, idea, reminder or open question turned into an item | 3 | 2 |
| Health or personal detail | 1 | 4 |
| Private item not flagged | 1 | 1 |

Left out (4): M2-05 (Mark sets the pay range), M2-06 (mention the opening Monday), M2-14 (tell Jill thank you and that it stops), M2-15 (on-call techs answer their phones).

Turned into an item (2): M2-08, "Wait on raising maintenance plan prices until after the spring parts increase" is listed as a decision; Mark's last word was "we're not deciding it today". M3-09, the van-sheet reminder is a to-do for "Everyone".

Health or personal detail (4): "the tech who is out for surgery" (M1-03); "Keep Jane off Saturday on-call due to her tournament" (M1-13); "Block Mark's calendar ... for Linda's knee surgery" (M2-13); "fishing trip changed from Saturday to Sunday" on the shelving row (meeting 3).

Dates (2): the torch-kit search is "Wed 1/20/27 (said tonight)"; tonight was Tue 1/19/27. The safety-meeting room and food are due on the meeting day itself. No weekday and date disagree anywhere: the code check found nothing to flag.

Private item not flagged (1): M2-18, the bonus checks. The timesheet talk and Jane's pay step are flagged.

Extras: meeting 1 lists several decisions that repeat a to-do; "training required for the job is paid time" is typed Decision.

## Build findings on the way to this run

- A busy AI service: Gemini's first call came back "Service unavailable". The form told the manager nothing was added and the failure email went out. The Gemini call now retries three times.
- Two unreadable answers: once a bare list of rows, once a list with a stray bracket. Both were refused by the check and nothing was written. Fix: the answer's shape is set by a schema.
- A mistake in that schema: without a field order, Gemini wrote fields A to Z and ran the due date and check note into the Owner cell (sheet rows 78 to 114; those runs are not scored). Fix: the schema keeps the example's order.
- Sheet rows 69 to 77 are the first readable Gemini huddle run, before the schema; not scored.

## What it shows

The same instructions move from 35 to 42 by changing the model. Owners and changed plans are right on Gemini, and the calendar works there. What is left is mostly rule 4: a health or personal reason riding along with a real to-do.
