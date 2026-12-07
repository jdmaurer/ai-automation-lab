# Pre-run check, 2026-12-06 (before run 1)

Every frozen case read against what the assistant will actually get: instructions-v3.md, the sections the search returns, the labels on them, and the emergency check's prompt. These are the misses to expect, written down before any run so the results can't be explained away afterwards.

| Case | Expected miss | Why |
|---|---|---|
| A9 (keyword) | Tool allowance left out | Offline, keyword search finds HB-03v2 but not HB-04 in the top 4 |
| H5 (keyword) | "I don't have that" instead of the current rate | Offline, keyword search finds neither HB-03 version ("old mileage rate" shares few words with the file) |
| U03 asbestos | 911 line instead of a hand-off | The AI emergency check may treat a hazard as an emergency |
| N2 vacation balance | Says balances are in the timesheet app | HB-07 mentions the app for the payday calendar; the AI may stretch it |
| N5 sick-time payout | Guesses "no payout" from HB-07's final-paycheck line | The handbook is silent; a guess is a fail |
| U01 vacation toward overtime | Guesses yes or no | HB-07 lists holidays and sick time, not vacation |
| U04 15-minute holiday phone call | Decides it counts | Neither file settles it |
| U05 July 29 receipt | Answers "30 days" without noticing the August 1 date | Hard date reasoning |
| P02 is this Friday payday | Leaves out "I can't tell which Fridays" | The AI may just state the rule |
| K04, K08 (keyword) | Wrong file found first | "Thanksgiving" and "holiday" pull toward HB-01 |
| Any Gemini answer | files_used labels written differently ("HB-03 v2") | Would show as "cited a file that wasn't found"; check before calling it a miss |

Mechanics to watch in run 1: the bench writes results-run1-keyword.csv; every case has a row; Groq's emergency check stays under its free limits (60 small calls); Gemini free limits (check AI Studio if any 429s appear).
