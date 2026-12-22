# Week 11 log

## Friday 12.18.26, about 3:45 PM to 9:30 PM — Planning Week 11 and freezing the meeting-notes test

The goal: plan Week 11 from the Master Calendar, testing every piece for whether it's worth doing before starting it.

Housekeeping. n8n came back up with all five published workflows on, and the Microsoft developer environment already showed activity on 12/17, so nothing needed running there.

Discovery. The first plan had me practicing a discovery interview with an AI playing the owner. I asked whether anyone would hire me because of a mock interview; nobody would, and a manager wouldn't read one. I had Claude check the marketing track first, and my workflow review kit already covers the calendar's discovery pack: the manager script, the meeting guide, the step walk, the cost worksheet and the notes prompt. It gets counted, not rebuilt. I also raised a bigger idea: an AI skill that interviews an owner about one process and says where AI fits and what to build. Claude worried it would give away my paid review. I decided it wouldn't: people who'd do everything themselves were never going to hire me, and a tool that works brings word of mouth. Before anything was called a repeat, I had the actual prompts compared. The Team AI Map is a meeting guide for a manager, not an interview, so the skill stays in the plan.

Meeting notes. I questioned the build from the ground up: a small company would just paste a transcript into Copilot, so why bring in n8n? The research answered it. Sellers offer it two ways, a prompt you run by hand and an automated version for businesses with volume. So it became two pieces: a quick win for managers, a prompt or skill so notes come out the same way every time, and a thin n8n version that completes all seven of the most-requested builds. When I asked whether I'd ever learn CRMs, the evidence pointed to lead intake as where CRM demand is strongest, so HubSpot's free CRM gets connected to the Rivertown lead intake.

The test. The test set is three made-up Bluffside meetings and a 48-item answer key, with traps: owners nobody agreed to, plans that change partway through, private HR items, and ideas that aren't decisions. I had small talk added, the Vikings and the Packers, kids' hockey, ice fishing, a family member in the hospital, and the meetings made longer, because that's where personal details and buried to-dos turn up. I approved the key, and it's frozen and tagged. I decided a slip is an expectation, not an exception: the manager reads every item before anything goes out, so slips are reported by kind and none fails a run automatically. The bar is 44 of 48. I turned down writing the notes by hand as a comparison; that was a rule getting in the way of common sense.

My role: ruling out the mock interview by asking who would buy because of it; sending Claude to the marketing track before anything was built twice; keeping the discovery skill after weighing what it gives away; insisting the actual prompts be compared before calling anything a repeat; asking who the meeting build is for, whether a small company would use it, and whether n8n was overbuilding; splitting it into a quick win and the n8n build; pushing for a real CRM so I learn to connect one; adding small talk and longer meetings; approving and freezing the key; setting the scoring so slips are expected; dropping the hand-written comparison; choosing Fable for the prompt and skill design.

Built with Claude: the check of every Week 11 piece against both repos; the three test meetings and the answer key, double-checked twice and tagged; the scoring rules; notes so this project and the marketing track know what each has built; the Week 11 plan in CURRENT_STATE.

## Friday 12.18.26, about 9:30 PM to 11:30 PM — Writing the meeting-notes prompt and checking it before any test

The goal: write the meeting-notes prompt, check it against the frozen test before running anything, and fix what the check found.

The purpose. The first draft was built around a manager approving a to-do list, and the talk had drifted into layouts. I stopped it and asked what this is for: who uses it, and would they actually sit down and use it? I compared it with boards and committees, where one person gets stuck writing up the meeting and sending the notes to everybody. Claude went back to the four research reports, and they describe the same thing: a transcript turned into a summary, the decisions, and who does what by when. So the prompt was rebuilt around three parts (what happened, what we decided, who is doing what by when) and one use: paste it in, read it over, send it. Formal board minutes, with motions and votes, are a different product and are parked until after week 12.

The prompt. I had every version double-checked for what each line would make the AI do, wanted and unwanted. Those checks caught real problems: two rules that disagreed about who owns a to-do, a rule that could have dropped the fact that someone is out, and dates the AI works out that look right when they're wrong. I asked whether a longer prompt would be a better one. Length costs the person using it nothing, but every added rule should fix a real slip. Version 1 was frozen and committed before the answer key or the transcripts were opened.

The check before the test. The pre-run table predicted, item by item, where the prompt would slip on the 48-item key: a blind check by a separate Claude that saw only the prompt, the transcripts and the key, and Claude's own read. Claude proposed fixing four gaps and leaving the rest for the test. I asked why we would run a test we already expected to fail in places; the point of the table is to fix first. So every gap where the prompt never told the AI something was fixed, and only things the prompt already says were left for the run to show.

Pay and private items. The answer key marks four items private, and the prompt had grown a rule that hid anything about pay. I asked when that would make sense: the notes go to the people who were in the meeting, and if pay is part of the meeting, it had better show up. The rule had been shaped by the answer key, which was written with the n8n build in mind, where to-dos go on the whole team's task list. Sensitive items now stay in the notes, and the person sending them gets a warning in the part they cut off before sending. Personal, family and health details still stay out everywhere. Version 1.1 is frozen.

The runs. I also asked why I would be the one pasting into four apps, when Claude has already run about 30 prompt tests for me that way. The runs and the scoring move to a new chat on Opus 5.5, and Fable stays on design work.

My role: stopping the work to pin down who the prompt is for and whether they would use it; bringing the board-and-committee picture that reset the purpose; asking for a double-check on every version; asking whether more words would help; insisting the gaps be fixed before the test, not after; catching that the pay rule was fitted to the answer key and replacing it with a flag for the sender; sending the mechanical runs to a cheaper model; approving versions 1 and 1.1.

Built with Claude: the prompt, versions 1 and 1.1, with a note on what changed and why; the pre-run table (a blind check and Claude's own read); ready-to-paste files for the 12 runs; the kickoff for the Opus chat.

## Friday 12.18.26 into Saturday, about 11:40 PM to 1:30 AM — Testing the meeting-notes prompt and cutting it down to notes you'd actually send

The goal: run the meeting-notes prompt in the AI tools a manager already has, and see whether the notes come out ready to send.

The first run. Copilot's notes from the 15-minute service meeting got the hard parts right: the callback nobody took stayed unassigned, the van moved to Friday, and nobody's surgery showed up. But they ran two screens long, with most things said twice. I asked whether a manager, or whoever takes the notes, would actually want this. They wouldn't; it needed a rewrite before it could go out.

Twelve runs or common sense. The plan was twelve runs across four apps, scored against a 48-item key. I asked whether anyone does that in real life with a meeting-notes prompt. They don't: you try it on a couple of real meetings, read it as the sender, fix it, and hand it over. Full scoring against the key belongs to the n8n build, where the to-dos go onto a team task list. We dropped the twelve runs.

Blazing Zebra. I asked whether the Blazing Zebra guides showed a better way, and whether Claude had actually read guide 3 or was going from earlier notes. It was going from notes, so it read the guide itself. The notes held up: the guide has no meeting-notes prompt, but its pattern is a few lines of instructions plus "match the example," with a warning to keep instructions under 200 words. Ours had about 290 words of rules, and the AI followed the rules over the example. We kept our built-in example instead of asking managers to supply their own, since the people who need this most don't have good past notes.

Cutting it down. Version 1.2 cut the rules to about 200 words. Each version after that changed a line or two, ran once in Copilot, and stayed only if it worked. One line stopped decisions from repeating to-dos. The next moved background into the to-do it explains, which also emptied the Decisions section, so version 1.5 limited that line to decisions that are one person's job. The notes went from 10,676 characters to about 3,900, with the same owners, dates and traps right.

Checking the result. Before moving to another app, I had Copilot run version 1.5 a second time to separate the prompt's effect from Copilot answering differently each time. Most of the leftover differences were Copilot's. Two false SENSITIVE flags came from our own wording. I asked why we wouldn't fix something that's wrong. The honest answer: tuning a safety rule on a meeting with nothing sensitive in it could break it where it matters. So we tested it on the leadership meeting instead, where it flagged all four real pay and personnel items and left out every health detail. The shop huddle with no speaker names and a ChatGPT run held up too. Version 1.5 is the one to use.

My role: asking whether the notes were something a manager would send; dropping the twelve-run plan as testing for its own sake; pointing us to the Blazing Zebra pattern and asking whether Claude had read the source itself; asking for a second run to separate Copilot's variation from the prompt's effect; asking why we wouldn't fix the false flags, which led to testing the rule on the meeting with real sensitive items; approving each version.

Built with Claude: prompt versions 1.2 through 1.5, with a note on each change; nine runs in Copilot and ChatGPT, saved word for word with run logs; the before-and-after comparison.

## Saturday 12.19.26 into Sunday 12.20.26, about 10:30 PM to 1:00 AM and 1:45 PM to 7:30 PM — Building the meeting-notes workflow in n8n

The goal: turn a meeting transcript into a list of decisions and to-dos that a manager checks before the team sees anything, and prove it on the frozen test.

Who it's for. The first plan held back some items from the manager. I asked who the list is for: if the manager is responsible for it, the manager sees everything. So there are two lists: the manager's, with every item, and the team's, with only what the manager marks for the team. A SENSITIVE flag is a nudge and never hides anything. I also wanted the build to handle customer meetings, since small firms meet clients as much as staff, and I kept the customer meeting inside the same made-up company so the test reads as one business.

The model, not the words. The first run scored 35 of 48, with 12 wrong dates. Before changing the instructions, I asked whether a higher thinking setting would help, then why we wouldn't try the calendar fix on the same AI before switching. Neither fixed the dates. Then I asked whether it could simply be the model. Same instructions, different AI: Gemini 3.5 Flash-Lite scored 42, and Gemini 3.8 Flash scored 46 of 48, past the bar of 44, with every date right.

A meeting it had never seen. The test meetings were short, so I had ChatGPT write a 34-minute customer meeting with 22 planted items. Its answers were fixed before the run, and the workflow found all 22.

The customer recap. I asked whether the meeting-notes prompt already covers the recap a customer would get. It got every item right but left a remark about one technician's paperwork, and a building sale the customer asked to keep quiet, in the part that gets sent. I chose to write a customer version. When I asked whether it was really ready, the answer was two more runs, then Copilot. I caught that the Copilot copy had been saved without its layout, so it was run again and saved properly. Then I asked whether it mattered that ChatGPT wrote the meeting and also tested the prompt; that led to a run in Gemini, which got every item right but was the least careful with private items.

Sharing safely. I had the instructions checked as the manager and as a techie. That showed anyone who can open a Google Sheet can open every tab, so the team list couldn't live next to the manager's. I chose a separate team file that pulls in only the approved rows, then had finished to-dos show on it and the preview tab renamed so nobody shares the wrong file. A crash now emails the alerts inbox, tested by breaking it on purpose.

Writing it up. I asked that the customer steps show what the message looks like, not describe it. On the front page, I pushed until the test results read clearly to a manager: what the two misses were, and why they matter. I also asked what the page is for, which settled that it shows what I did and what I learned, in plain words. And I asked not to be handed drafts to read until they're finished.

My role: deciding the manager sees everything and the team sees only what the manager approves; adding a customer meeting in the same company; setting the test order (calendar on Groq before switching) and asking whether the model was the problem; approving the switch to Gemini; asking whether the existing prompt covers a customer recap and choosing a customer version; asking for more runs before trusting it; catching the Copilot copy saved without its layout; questioning whether one AI writing and testing the meeting mattered, which led to the Gemini run; choosing the separate team file and showing finished to-dos to the team; making the customer steps visual; pushing the test results into plain English for a manager; approving the runbook, the customer prompt and the front page.

Built with Claude: the n8n workflow and its sheets; the team file; the crash alert; meeting 4 and its answer key, with ChatGPT; six scored rounds of the workflow and five runs of the customer prompt, saved with run logs; the customer version of the prompt; the runbook and the front page.

## Sunday 12.20.26 into Monday 12.21.26, about 10 PM, then 6:15 PM to 8:20 PM — Designing the Task Walk and getting it ready for a fair test

The goal: design a tool that walks one person through one task they do over and over and says where AI fits, then get it ready for a fair test.

What it's for. I asked for the plain version first: who is this for, would they actually sit down and do it, and are we rebuilding something we already have? The research and my own earlier decisions answered it. People leave a good workshop with something that works, not a plan, and a busy person won't sit through thirty questions for a page of advice. So it became short, and it ends with something to try that day. The actual prompts were compared again: the Team AI Map picks a task, this walks its steps, and the paid review goes deeper.

Who it's for. The plan said "an owner," and I asked why. The method was always built around the person who does the task, since they're the only one who knows the real steps, so that's who it's for now. I also pushed back on a warning that had started showing up on every line: say it once, and trust people to use judgment.

The calls. The four calls came from my workflow review, in wording I hadn't settled yet. "Stop" read to me as "halt," so it became "Drop." I had the set checked again, and it gained a fifth call for a step that needs a plain automation and no AI, a mistake the offer research warns about.

A fair test. I had ChatGPT write the three hidden fact sheets and ran the brief myself: a different company's AI doesn't share the blind spots of the one that wrote the prompt, and the prompt was frozen before the sheets existed. I approved all 18 hidden problems, one sheet at a time. I asked what a manager and a technical reviewer would want from the results, which added a count of bad advice given and a pass bar set before the first run. I also proposed a fresh fourth sheet for the final number, as on the meeting build.

Fixing before running. Claude expected the tool to miss one hidden problem and suggested deciding later whether to fix it. I asked why we would go into a test predicting a wrong answer. So the whole table was built first. A separate Claude, seeing only the prompt, the sheets and a script of the answers, predicted 4 hidden problems found, 9 unsure and 5 missed, out of 18. Every miss was something the prompt never asked. After the fixes, each written as a general rule, a second check predicted 10 found, 8 unsure and none missed. I approved version 1.1 and set the bar: at least 14 of the 18 hidden problems found, at least 14 of the 18 calls right, and none of the six tempting wrong answers given.

Copilot. I expect most people who use this to be on the lowest company Copilot plan, so free Copilot is the first place to test it. It's also the tightest, at about six test chats a day.

My role: asking who it's for and whether they'd finish it; changing it from owners to whoever does the task; cutting a spreading warning down to one plain line; catching that "Stop" read as "halt"; choosing ChatGPT to write the fact sheets and running the brief; approving the 18 hidden problems; asking what a manager and a technical reviewer would want to see; proposing the fresh fourth sheet; insisting that predicted misses be fixed before the run; approving versions 1 and 1.1 and setting the pass bar; moving the runs to a new Opus chat.

Built with Claude: the design and two versions of the prompt; the brief for the fact sheets; the script of what each made-up person says; two blind checks before any run; the scoring rules; the note to the marketing track.

## Monday 12.21.26 into Tuesday 12.22.26, about 8:45 PM to 12:15 AM — First Task Walk test runs, and changing the test tool

The goal: run the Task Walk on the made-up businesses and find out whether it catches the problems hidden in them.

A fair score. Before the first run, one scoring question came up: on 5 of the 18 steps, the fact sheets allow a second answer. I had it double-checked before saying yes. It counts only when the advice also names that step's hidden problem, and every score says how many came that way.

The bakery, twice. In free Copilot, version 1.1 got all 6 calls right, gave no bad advice, and found 4 of the 6 hidden problems. Both misses were problems it mentioned without saying what to do. I approved one change, that a leftover problem always comes with one thing to do about it, and the rerun found 5 of 6 with every call still right.

Checking a fix before using it. For the print shop, the proposed fix was a line about work you hand off. I asked for a check that it was worth doing and wouldn't cause something we didn't want. It would have: the first wording fit the last step of almost any task. The version I approved asks whether anyone would notice if the work went missing.

Changing the test tool. The print shop run stopped at Copilot's daily limit, right before its answer. I asked why the pass bar was only for Copilot. The reason in the notes was that Copilot is the weakest tool most people have, and nobody had measured that. I had it checked on Microsoft's own pages. Microsoft doesn't claim paid Copilot answers better than free, only that it has higher limits and better access at busy times. So I moved the test to Gemini, which I already pay for. The passing score stays the same. The Copilot runs stay on record and don't count, and Copilot gets one run at the end, because people at companies will use the prompt there.

My role: having the scoring rule checked before the first run; approving versions 1.2 and 1.3; asking for the check that caught a wording that was too broad; asking why the bar was tied to one tool; questioning the untested assumption behind it; deciding to move the test to Gemini, with Copilot as one check at the end.

Built with Claude: the three Copilot runs, saved word for word and scored; prompt versions 1.2 and 1.3; the reading of Microsoft's pages; the predictions for the Gemini runs.
