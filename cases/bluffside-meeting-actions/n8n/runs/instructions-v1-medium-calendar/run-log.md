# Build 5, run 3: calendar added to the request, Groq at medium, shop huddle only (12/19/26)

One change from run 2: the workflow's code now hands the AI an eight-week calendar ("look dates up here; don't work them out"). Workflow version "v3 calendar, thinking medium 12-19-26", run 1215. Josh's call on the order: test the calendar on Groq straight away, before trying another model. Rows are saved word for word in `manager-list-after-huddle-calendar.csv` (sheet rows 59 to 68).

| Shop huddle on Groq | Low | Medium | Medium + calendar |
|---|---|---|---|
| Key items found | 8 of 10 | 9 of 10 | 9 of 10 |
| Wrong dates | 2 | 3 | 2 |
| Wrong or guessed owner | 1 | 1 | 1 |

The calendar did not fix this model's dates
- The shelving is "Sat 1/21/27" for the third run in a row. The calendar in the same request shows Sat 1/23/27.
- The scrap-yard run reads "Next week (by Fri 1/27/27)". The calendar shows Fri 1/29/27; 1/27/27 is a Wednesday.
- The inventory sheets are right again (Fri 1/22/27, owner "All techs").

Still wrong apart from dates
- The shelving's owner is now Jack alone. The transcript names John and one unnamed person.
- The Friday cleanup and the inventory sheets are each listed twice (once as a Reminder).

What it shows: on this model, wording, more thinking and a lookup table all leave a wrong date that looks right. A date check in code (does the weekday match the date?) would have caught every one of these.
