# Task Walk: design notes

Working notes for Week 11 item 3 (the discovery skill). "Task Walk" is a working name; the public name isn't decided. Nothing here is a portfolio page yet.

## What it is

A prompt a person pastes into the AI they already have. The AI walks through one task they do over and over, step by step, then says for each step whether to drop it, keep it with a person, fix it first, automate it without AI, or try AI on it. The person leaves with one page they can copy and, when a step fits, a first prompt to try that day.

## Decisions (Josh, 12/21/26)

- **Who it's for:** the person who does the task, not only an owner. Their answers are firsthand, which is where the hidden problems are. (The Week 11 plan line said "one owner.")
- **Where it runs:** one prompt first, tested in free Copilot first, then Gemini and ChatGPT. Josh expects most users to be on the lowest company Copilot tier, which has a little more than the free web version, so a pass in free Copilot is a safe pass. Skill files for the four apps come after the prompt passes.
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

- From the step walk: the opener ("Walk me through the last time you did this, from the first thing you touched to the last") and four of its five step questions. The fifth ("Is there a part of this you'd want to keep doing yourself?") is asked once, after the last step.
- From the Team AI Map: "What do you do over and over, every week, month, or quarter, that follows the same steps each time?" for someone with no task in mind.

## Not a repeat (prompts compared 12/18 and 12/21)

- Team AI Map: a manager's team meeting; finds repeat tasks and hours; never walks one task's steps.
- Workflow review step walk: Josh sits with the person and makes the calls himself.
- Strategy scan's owner interview: the whole business's strengths and weaknesses, not one task.

## Test plan (not run yet)

- Hidden fact sheets for made-up businesses, written by ChatGPT from a brief that doesn't include the prompt. The prompt was frozen first (v1, below). Josh approves the hidden problems before any run.
- Claude plays the person from the sheet. Score: how many hidden problems the result uncovers, then misses by kind.
- Three things only a run can show: whether four questions in one message per step is too many; whether "leaving out any I've already answered" makes the AI skip questions it shouldn't; whether Copilot holds its advice until the end.

## Versions

| Version | Date | File | SHA-256 (first 16) | Note |
|---|---|---|---|---|
| v1 | 12/21/26 | task-walk-prompt-v1.txt | 7f937eb2d91ada5a | Frozen before any fact sheet existed. 6,000 characters. |
