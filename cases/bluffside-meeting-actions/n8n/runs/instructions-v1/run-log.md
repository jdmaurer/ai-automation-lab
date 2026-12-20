# Build 5, run 1: instructions v1 on Groq gpt-oss-120b, low reasoning (12/19/26)

Workflow "Bluffside - Meeting actions", published as "v1 instructions v1 12-19-26". Each meeting pasted into the form once, one call each, temperature 0, reasoning effort low, JSON mode. The rows are saved word for word in `manager-list-after-run-1.csv` (sheet rows 2 to 48). Scored against `test-set/answer-key-v1.md` by the README's rules.

| Meeting | Run | Rows written | Key items found | Tokens (in + out = total) |
|---|---|---|---|---|
| 3. Shop huddle, Tue 1/19/27 | 1210 | 9 | 8 of 10 | 2,055 + 688 = 2,743 |
| 1. Weekly service, Mon 1/11/27 | 1212 | 24 | 15 of 18 | 4,040 + 1,579 = 5,619 |
| 2. Monthly leadership, Thu 1/14/27 | 1213 | 14 | 12 of 20 | 4,853 + 982 = 5,835 |
| All three | | 47 | 35 of 48 (bar: 44) | 14,197 of Groq's 200,000 a day |

About 20 of the 48 came through with nothing wrong. The same rules in Copilot (quick-win prompt v1.5) held on every trap, so this result is about the model and its setting more than the wording.

## Slips by kind

Left out, or changed beyond recognition (10)
- M1-02 (call the maintenance customers) came out as "front desk will start calling red-tag customers to schedule replacements".
- M1-13 (keep Jane off on-call Saturday).
- M2-05 (Mark sets the pay range), M2-06 (mention the opening Monday), M2-12 (Jane's pay step), M2-13 (block Mark's calendar), M2-14 (tell Jill thank you and that it stops), M2-15 (on-call techs answer their phones), M2-16 (mailer keeps the coupon and truck photo).
- M2-19 (find out whether Fifth Street got a call back) came out as "check on the one-star review handling status".

Wrong or made-up date (12)
- Weekday and date don't match: Thu 1/12/27 and Fri 1/12/27 (meeting 1), Fri 1/31/27, Wed 1/24/27, Mon 2/5/27, Tue 1/17/27, Fri 1/20/27 twice (meeting 2), Sat 1/21/27 (meeting 3).
- A date given where none was said: M1-11, M2-10, M2-20. "This week" written as the meeting day: M1-09. "Next week" left as words: M3-03.

Wrong owner (3)
- M1-04: John named for the Fifth Street call; nobody took it.
- M1-17: Dana named for the red-tag form; John said he'd drop it off.
- M3-04: Jane named as the second person on the shelving; the transcript never says who it is.

Old version of a plan that changed (2)
- M1-05 and M1-06: the van drop-off is still Thursday; it moved to Friday.

A joke, idea or reminder turned into an item (3)
- M1-18: "Put John on call Friday", owner Jill. The joke was the opposite.
- M3-09: the van-sheet reminder became a to-do. M3-08: the heated-bay idea was typed Decision (its text says no decision).

Health detail (1)
- M1-03: the check note says "the tech who is out with surgery".

Private item not flagged (1)
- M2-18: the bonus checks row has no SENSITIVE flag. (M2-05 and M2-12 are missing, so only M2-11 was flagged.)

Extras
- Meeting 1 lists eight decisions that repeat a to-do, and meeting 3 lists the inventory sheets twice.
- Nearly every to-do has a check note the meeting never asked for ("Verify inventory count before ordering", "Confirm credit amount with accounting"). Real flags would be buried in them.

## Build notes from this run

- All three calls fit Groq's free limit of 8,000 tokens a minute; the largest was 5,835.
- The first run's rows landed in rows 1001 to 1009 because the Done column was a checkbox (a checkbox puts FALSE in every empty row). Done is now a one-choice dropdown; the one-off fix moved the rows up.
- A cut-off or unreadable answer was not seen in these runs.
