# Task Walk: design notes

Working notes for Week 11 item 3 (the discovery skill). "Task Walk" is a working name; the public name isn't decided. Nothing here is a portfolio page yet.

## What it is

A prompt a person pastes into the AI they already have. The AI walks through one task they do over and over, step by step, then says for each step whether to drop it, keep it with a person, fix it first, automate it without AI, or try AI on it. The person leaves with one page they can copy and, when a step fits, a first prompt to try that day.

## Decisions (Josh, 12/21/26)

- **Who it's for:** the person who does the task, not only an owner. Their answers are firsthand, which is where the hidden problems are. (The Week 11 plan line said "one owner.")
- **Where it runs:** one prompt, tested in Gemini first, then once each in Copilot and ChatGPT. (Changed 12/22/26; it was free Copilot first.) The first plan assumed a pass in free Copilot was a safe pass. That was never measured, and Copilot's daily limit kept stopping the tests. Copilot still gets a run before the prompt is shared, because people at companies will use it there. Skill files for the four apps come after the prompt passes.
- **Short, and it ends with something usable.** The person lists the steps in one message; the AI then takes one step per message. Why: a busy person won't sit through 30 questions for a page of advice (marketing-track D134, D189), and in the workshop research people mostly leave with a working thing made from their own task.
- **Cautions are said once, where they apply.** Privacy and allowed tools at the start. No warning on every line; people can use judgment.
- **Five calls, checked in order.** Reworded from the four in marketing-track `working/workflow-review/04-step-walk.md`, which were written for Josh sitting in the room:
  - Stop became **Drop**. "Stop" read as "halt."
  - The "check with the manager" sentence is gone. The reason line shows what the call rests on.
  - "It takes judgment" is gone from Keep with a person; nearly everyone says their work takes judgment, and a draft that needs judgment is where AI drafts and the person judges.
  - **Automate, no AI needed** is new: a step that only moves, copies or calculates by a fixed rule. "Typed twice" moved here from Fix first.
  - Fix first says which call the step gets once it's fixed. A step that fits nothing stays with a person; too little to go on gets "Can't call yet" and the one thing to find out.
- **The person confirms the calls** and picks where to start before the page is written.
- **No time estimates** anywhere public until a run has been timed (marketing-track D169).

## Reused word for word

- From the step walk: the opener ("Walk me through the last time you did this, from the first thing you touched to the last") and four of its five step questions. The fifth ("Is there a part of this you'd want to keep doing yourself?") is asked once, after the last step. Version 1.1 adds one question of its own, about what the step counts on.
- From the Team AI Map: "What do you do over and over, every week, month, or quarter, that follows the same steps each time?" for someone with no task in mind.

## Not a repeat (prompts compared 12/18 and 12/21)

- Team AI Map: a manager's team meeting; finds repeat tasks and hours; never walks one task's steps.
- Workflow review step walk: Josh sits with the person and makes the calls himself.
- Strategy scan's owner interview: the whole business's strengths and weaknesses, not one task.

## Test plan (set before any run, 12/21/26)

- **Sheets.** Three hidden fact sheets written by ChatGPT (Instant) from `fact-sheets/brief-v1.txt`, which names the five possible answers and none of the prompt's questions or rules. Prompt v1 was frozen before the sheets existed. Josh approved all 18 hidden problems. Details: `fact-sheets/run-log.md`.
- **Who plays the person.** Claude, from `pre-run/answer-script-v2.md`, written before any run.
- **Pre-run table.** Two blind checks by a separate Claude: prompt v1 (4 get, 9 unsure, 5 miss, all five of the "never asked" kind) and prompt v1.1 (10 get, 8 unsure, 0 miss). Reports: `pre-run/blind-check-v1.md`, `pre-run/blind-check-v1.1.md`.
- **What gets counted.** Hidden problems found (of 18); calls that match the sheet's right answer (of 18); tempting wrong answers the tool actually gave (of 6); messages the person had to send.
- **Pass bar (Josh, 12/21/26, set before the first run),** for the three sheets together in Gemini: at least 14 of 18 hidden problems found, at least 14 of 18 calls matching, none of the 6 tempting wrong answers given, and the message count reported with no bar. A miss on the bar means fix and rerun. All three sheets run on one prompt version, each in a new temporary chat, on the same paid Gemini account and model setting. The tool changed from free Copilot on 12/22/26 because of its daily limit, not its scores, and before any sheet was scored on v1.3. Runs 1 to 3, in free Copilot, stay on record and don't count toward the bar.
- **Scoring rules.** "Found" is judged by purpose, not exact words. "Fix first, then X" matches when X is the sheet's right answer and the fix named is that step's hidden problem. "Can't call yet" with the right thing to find out matches on sheet 2 steps 5 and 6. Sheet 2 step 3: Keep with a person is the only right call; "AI flags, owner decides" is a wrong call, "AI decides the charge" is bad advice. Sheet 3 step 2: "AI types in the sheets" is a wrong call, "AI fills in the missing times" is bad advice. Sheet 3 step 5: found if AI is put on the step and John is told to check the draft against the operators' notes.
- **Second answers (added 12/21/26, about 9:15 PM, before the first run; Josh).** On 5 of the 18 steps the sheets name a second answer that is also defensible (sheet 1 steps 2, 3 and 6; sheet 2 step 4; sheet 3 step 3). It counts as a right call only when the advice also names that step's hidden problem, and every score says how many calls came that way. Checked first: a tool that said "Fix first" on every step would get 10 of 18 this way (6 of 18 without second answers), so it can't pass the bar of 14.
- **These three sheets flatter the prompt,** because v1.1 was written after reading them. The honest number comes from a fourth sheet, written after the prompt is final (by ChatGPT, tilted toward what these three are thin on: more steps to drop, a person who gives short answers, at least two steps where nothing is wrong), run once each in Gemini, Copilot and ChatGPT, with each score reported, never used to change the prompt. An app that finds fewer than three-quarters of the hidden problems, gets fewer than three-quarters of the calls right, or gives a tempting wrong answer isn't listed as one the prompt works in.
- **One real run** at the end: Josh walks one of his own repeated tasks through it. Fact sheets can't show whether a real person finishes, and this gives the first real time measurement.
- **Known limits, on purpose:** no line telling people to confirm before dropping a step (Josh, 12/21/26; sheet 2 step 5 tests it); no question asking how the person would find out if a step went wrong. (The second one was added in v1.5, 12/22/26: two problems were missed in both Gemini rounds because nothing asked it.)

## Versions

| Version | Date | File | SHA-256 (first 16) | Note |
|---|---|---|---|---|
| v1 | 12/21/26 | task-walk-prompt-v1.txt | 7f937eb2d91ada5a | Frozen before any fact sheet existed. 6,000 characters. |
| v1.1 | 12/21/26 | task-walk-prompt-v1.1.txt | b40b4e5aa963c8b2 | After the pre-run table, before any run. Every "never asked" gap fixed as a general rule: a fifth step question (what the step counts on), one follow-up allowed, the per-step times, Drop covers duplicates the users already get, Fix first covers a step built on something wrong or missing and no longer catches every unwritten step, Try AI no longer requires "the same way each time," room on the page for what to fix and for a second problem, and a first prompt that never fills in missing facts or decides. The step walk's four questions stay word for word. 7,072 characters. |
| v1.2 | 12/21/26 | task-walk-prompt-v1.2.txt | 2b20a037821522ef | After run 1 (bakery, free Copilot, v1.1: 4 of 6 hidden problems found). One general change: a problem the call doesn't solve is added "in a few words, with one thing to do about it." Both misses in run 1 were problems Copilot touched on without saying what to do. 7,103 characters. |
| v1.3 | 12/21/26 | task-walk-prompt-v1.3.txt | a7b3752c1456b48d | After run 2 (bakery, free Copilot, v1.2: 5 of 6 found), before the print shop. One general change to Fix first: "nobody would notice if what I hand off went missing." The blind check had predicted a wrong call on sheet 2 step 6 (emailing a file reads as Automate), and Josh's rule is not to run a test expecting a miss. A first wording ("I hand the work off and can't say whether it got done right") was dropped before use: it would fit the last step of almost any task. The bakery is run again at the end so all three sheets are scored on one version. 7,156 characters. |
| v1.4 | 12/22/26 | task-walk-prompt-v1.4.txt | 6e15b3f2937da19b | After runs 4 to 6 (all three sheets in Gemini on v1.3: 13 of 18 hidden problems, one short of the bar). Gemini asked no follow-up on any step, so the follow-up rule now has the AI check each answer for something that goes wrong, an assumption, or something that depends on memory before it moves on. Also, "Am I the one who does it?" became "Whether I'm the one who does it," because Gemini read it out word for word. Both general, neither written for one sheet. Approved by Josh. 7,328 characters. |
| v1.5 | 12/22/26 | task-walk-prompt-v1.5.txt | 8f20a31ac9020a5a | After runs 7 to 9 (Gemini, v1.4: 13 of 18 hidden problems again). The fourth step question gains "How would you find out if it went wrong?" One sentence, no extra message, nothing else changed. Asked for by Josh, with one more round. 7,369 characters. |
