# Bluffside meeting actions — test set (FROZEN 12/18/26: transcripts and answer key v1)

What the build does (from the November "what gets built" research, build 5, "Meeting recap to action items and tasks"): a meeting transcript goes in; the AI lists decisions and to-dos with who owns each and by when; it flags what's unclear instead of guessing; the manager approves each one; approved to-dos go to the team's task list. Nothing is sent automatically. Who it's for: managers at small service businesses. Recording is not part of the build; it starts from the transcript the meeting tool or a phone app already made.

## Files

- `meeting-1-weekly-service-transcript.txt` — Teams meeting, speakers named, Monday 1/11/27
- `meeting-2-monthly-leadership-transcript.txt` — Teams meeting, speakers named, owner present, Thursday 1/14/27
- `meeting-3-shop-huddle-transcript.txt` — in person, phone transcript with no speaker names, Tuesday 1/19/27
- `answer-key-v1.md` — 48 items and what passes for each

The test set follows ChatGPT's "Meeting-to-Action Board" design in the research: made-up meetings, a staff list, and traps for unclear owners and conflicting dates. Added here: a private HR item, a decision that changes partway through, a to-do touching someone who wasn't there, and an in-person transcript with no speaker names, and small talk (football, kids' hockey, ice fishing, family health) with three real to-dos buried in it (Josh, 12/18). Names: Mark Halvorsen and Dana Lindgren (already Bluffside's owner and office manager); everyone else is Jack, Jill, John or Jane.

## Known gap

The research suggested 30 to 45 minute meetings. After the small talk was added these run about 6 to 17 minutes (about 5,200 words in all), so they're still shorter than that. Trigger: if the first run passes nearly everything, add one long meeting before calling the build done.

## Scoring rules (Josh, 12/18/26)

- Each item: found or not; owner right (or flagged unclear); due date right (or flagged).
- Slips are expected, not exceptions: the manager reads and approves every item before anything goes to the team. No slip fails a run automatically. Each run reports its slips by kind: wrong owner, old version of something that changed, small talk or a not-an-action turned into an item, a personal or health detail, a private item not marked private. The key's "critical fail" notes name these kinds.
- The kinds that look believable to a busy reviewer (a wrong owner, an old date) go at the top of the reviewer's checklist in the build's directions.
- Extra items not in the key are reviewed one by one: a real item the key missed is a key fix (v1 stays frozen, the fix goes in v2, scores reported on both, as with Bluffside); an invented one counts as a slip.
- Release bar: at least 44 of 48 items found, with the slips listed for the reviewer's checklist.
