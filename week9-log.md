# Week 9 Log

## Saturday 11.22.26 to Wednesday 11.25.26 — Choosing Weeks 9-12 from what people actually buy

I brought the "what gets built" research into the intensive: four AI research runs on what consultants actually build for small businesses. Claude's first answer was far too long, but the main finding was right. Four of the seven most-requested builds already exist in my repo: lead intake (Rivertown), email triage, quote drafts and the weekly report (Driftless), and the document assistant (Bluffside). Rebuilding them on new sample data would be hours with nothing new learned.

What's actually new: invoices and receipts into a review sheet, and meeting notes into decisions and follow-ups. I've done invoices into Excel by hand for a client before, so I know that one is real, and I made sure it didn't get dropped as just a research item. The output has to open in Excel.

Decision: the invoice build becomes Week 9 itself, in n8n. Week 9's real skills (calling the AI service directly, logging every run, a spending cap, a fixed test set rerun after every change, a code scorer) all fit inside it, so nothing from the original Week 9 is lost. Meeting notes go inside Week 11. Payment and quote reminders stay on the list. Local models come after Week 12.

I pushed on the Microsoft deadlines. I put a card down for the mailbox trial, and I didn't want a surprise in two weeks over the holidays. We went through every account with a card or an end date. Nothing in Weeks 10-12 needs paid Microsoft. Before December 8: record the Driftless demo, a short Copilot session, a 10-minute account check, and turn off the mailbox flows.

I also had Claude read three talks: Diego Oppenheimer on AI research, the Atlassian CEO, and the Dock founder. Diego's method is the useful one here: write claims, not reports, and test only the uncertain claims in conversations. That shapes my December talks. The other two are marketing material, and I passed them to the marketing project with a video idea.

Independent: insisting the invoice-to-Excel build stays because I've seen the need firsthand; catching the risk of a surprise Microsoft charge; asking that nothing be dropped just because it wasn't confirmed; deciding which of the videos mattered.

With help: mapping the research onto my existing cases; checking Week 9 piece by piece; the deadline and billing table; writing it all into CURRENT_STATE so the next chat starts by asking me about the parked items.

Overnight (Claude, while I slept): a demo record for the Driftless video (DEMO-05) and a draft invoice test set (12 files, answer key, supplier list), marked draft until I answer the open questions.

## Wednesday 11.25.26, morning — Correcting the Week 9 plan

I caught two problems. First, my own memory: the client job I'd done wasn't invoices. It was a nonprofit manager's admin paperwork, handwritten pre-printed forms, with a GPT pulling specific boxes from several forms. Second, the overnight plan had moved Week 9 into n8n and quietly dropped the calendar's point of going beneath low-code, and with it the place Python gets applied. The rule is that we add what clients buy; we never lose a skill.

We read the research again. All four runs list documents into a sheet with a review step, but none mention handwriting, and proof of paid jobs is thin. What's actually sold is the reliable process around the reading, not the reading. Handwritten forms stay in as my firsthand evidence, to test in December conversations.

Agreed split: n8n for the workflow a client would keep; Python only where it's genuinely the better tool, mainly the test bench that proves the workflow works. Claude writes the code; I supervise and explain it back. How I learn Python is still open; I have more questions.

Independent: catching the invoice mistake in my own memory; spotting that skills were being replaced, not added; asking whether Python was being forced.

With help: rereading the four research runs; comparing the plan to the calendar's Week 9 line by line.

## Wednesday 11.25.26, evening, to Thursday 11.26.26, 1 am — First build night

The goal: stop office staff from retyping paperwork into the computer. AI reads only the needed fields into a review sheet, fixed rules check them, and anything doubtful goes to a person. I built the test set around a made-up heating and plumbing company, Kettle Creek: supplier parts invoices plus technician work orders, 50 cases. The first version of the workflow had no AI reading yet. Each file came with its correct answers filled in, so we could check that the rules worked before adding AI.

Early in the night, I caught Claude slipping back into click-by-click instructions, which we had already agreed to stop. I pointed out what it was costing us: an hour lost to file pickers and table imports. I questioned whether the approach was working at all, and we changed it. I signed Claude into the browser panel, and it ran the n8n setup and tests itself. On the first run it found a real bug. One step was dropping the attached file, so we added a step that puts it back.

To check that I understood the rules before trusting them, I predicted where four tricky files would land before each run: the same file sent twice, a damaged PDF, 14 hours on one visit, and a revised invoice. All four were right.

I also went beneath n8n with Python, to see what the no-code tool hides and to prove the workflow works. Claude wrote the code and I supervised it. First came one direct call to the AI service. Then eight tests of what happens when something goes wrong: no key, a wrong key, too many requests, the service down, a garbled answer, an answer in the wrong shape, no answer in time, plus one normal call. All eight were handled safely. Every run leaves a log line with a tracking number and a time, and one command summarizes them. A scoring program compares what the workflow put in the tables with the correct answers, broken out by invoices, work orders and handwritten forms. Tonight's 100% only proves the rules work, because the AI wasn't reading yet.

Next, choosing which AI reads which file. We kept Groq for printed PDFs and photos because I'd used it since Week 4, so the setup and its limits were familiar. Google's Gemini reads phone scans, because Groq can read a picture but not a picture saved inside a PDF. That split came from habit, not testing. I questioned it as soon as we looked at Gemini's plans, and it changed after run 1. Using Groq was still a learning moment: I saw its limits firsthand. If Gemini's paid tier doesn't train on client data, I'd likely use Gemini alone. Before using Gemini, we checked its free tier: 500 requests a day is plenty for 50 files, but Google may use free-tier data, so only made-up data goes through it.

I wrote the handwritten test files myself: four sheets, saved as seven files. I noticed that the "|" I drew between columns made "2 washers" look like "21," so that became a test of its own. I asked whether my handwriting should be public, then decided it's exactly what a client wants to see. The signatures are in my quick handwriting, and with AI someone could probably turn them into a convincing copy of my real signature. So the originals stay private, and the public copies have the signatures blacked out. Before freezing the test set, I asked for a logic check. It found that when a document is sent twice, a miss on the first copy would also fail the second, so the scorer now reports the second as blocked instead of counting the same miss twice. Then we froze the 50 cases so they can't change between runs.

My role: set the goal; made the design decisions and chose what to test; brought the client research and my own experience with handwritten forms; caught the slip back to click-by-click and changed the approach; four correct predictions; spotting that "|" reads as a 1; deciding the handwriting goes public and the signatures stay private; asking for a logic check before freezing; arguing for sealed results.

Built with Claude: the workflow and its debugging; the Python scripts, which I supervised; setting up the Groq, n8n and Gemini keys; checking Gemini's limits and data terms.

## Thursday 11.26.26, evening — Rethinking the Copilot plan

The goal: learn the Copilot that client staff will actually use, not just its chatbot. I questioned whether Claude's 90-minute free Copilot session was worth the time. I already know chatbots. What I've never used is Copilot inside Excel and Word, and that needs the paid license, so my lab account can't show it. DataCamp has Copilot courses that can.

Claude first said to do the full Copilot Studio course, then said to skip it because Bluffside already covered it. I pushed back: Bluffside got built, but I don't feel like a competent Copilot Studio builder yet. With n8n, I took DataCamp courses first, and that's why the builds made sense. Built isn't the same as learned. Claude then checked my files against the course outline item by item instead of guessing.

New plan, easiest first: Working with Microsoft Copilot (the overview, including Microsoft's prompt framework that clients will know); a 20-minute check of free Copilot in Outlook on my lab inbox before the subscription ends Dec 9; Copilot in Excel (the biggest win for the people I'll train); the full Copilot Studio course; and a solo Bluffside rebuild only if Microsoft extends my trial.

My role: questioning whether the plan was worth 90 minutes; bringing in the DataCamp courses; being honest that built isn't the same as learned; putting the easiest course first.

Built with Claude: reading the course outlines; checking them against what Bluffside and Driftless already cover.

## Monday 11.30.26, evening — Run 1 predictions, the walk-through, and run 2

The goal: find out how well the AI actually reads the 50 test files, and fix what it gets wrong.

Before opening run 1's score, I predicted the results. Predicting all 50 one by one made no sense from a one-line description each, so I traced the workflow in n8n first, then predicted by group: printed files right, anything where the AI had to judge or read handwriting unsure. I committed the predictions before opening the score.

Run 1 scored 46 of 50, and 45 once we fixed the scorer, which had passed one case for the wrong reason. All 24 of my "right" calls held; the real misses were all in my "unsure" group. Walking through them, most turned out to be problems in how we set up the test, not the AI. The prompt never said that "N/C" means no charge. There was no "receipt" document type. My instructions for the handwritten sheets said only "Signature: scribble," so I signed the technician's name while the answer key expected a customer's. Only one was a real reading miss: Groq called one of my handwritten sheets two documents.

The lesson: almost all of these should have been caught before the run. Our logic check before the freeze looked only at how the test would be scored, never at whether the prompt could pass each file. Now, before every run, Claude reads each test file against the prompt and the AI that will read it, field by field, and lists the misses we can predict.

The receipt made me ask what the sheet is for. A receipt is already paid; an invoice is a bill still owed. The sheet's job is paper in, typed rows out, flags for a person. So receipts get their own type, and a person decides reimbursement or card match. A reimbursement system would mean rebuilding the accounting software.

Fixes in v0.3: a list of the client's shorthand (like N/C) kept with the client settings, a receipt type, "signed" meaning anything written on the signature line, and photos read by Gemini instead of Groq. Run 2: the 11 affected cases passed, then all 50 passed. No fresh 50 and no repeat runs: the fixes are general rules, and the real next test is a pilot on a client's real paperwork.

My role: switching from 50 one-by-one predictions to groups; asking who the predictions page was really written for; pushing "design error or test error" until we found the real cause; asking why a no-charge ticket still showed 95.00; arguing that teaching the AI company shorthand isn't overfitting; asking whether one reader could do everything, which moved photos to Gemini; catching that a receipt isn't payable and asking what the sheet is for; refusing to own a signature problem that came from the instructions; pointing out that most misses should have been caught before the run; deciding more testing on made-up data would teach nothing new; rewording the caveat until it said what actually happened.

Built with Claude: the block cheat sheet; reading the test files against the prompt; the scorer and answer key fixes; building and publishing v0.3 and running the test bench; the evaluation write-up.

## Tuesday 12.01.26 — Finishing the logs, a manager's walk-through, and the plan to finish Week 9

The goal: close out Week 9's paperwork so the last build steps can start.

I reviewed Claude's three log drafts paragraph by paragraph. That showed why the drafts weren't working for me: they buried the goal, used build jargon, and made it sound like Claude did the work while I watched. I set the rules for future entries: goal first, plain English, my decisions up front. That took an hour, so from now on Claude writes them that way and I only check flagged lines.

Explaining v0.3 back turned into something better. I've walked through the workflow three times, and nobody explains it from memory; you walk a manager through the sheet. So we wrote a plain-English walk-through, one row per block on screen. It took several passes: keeping the original wording when it moved into the table, explaining the two forks (what kind of file it is, and whether a PDF has typed text) so a manager can follow both paths, and splitting rows that had been lumped together. This walk-through may be what makes a manager buy it.

Reading its closing line, I asked whether a person really approves every row. Not in any way the workflow records. It never enters anything into the accounting software, but there's no "approved by" column. That gap goes to the Excel step.

I questioned the second full run of all 50 files. The test set already covers it: an exact resent invoice, an exact resent work order, and the same handwritten sheet sent again as a photo all landed as duplicates in run 2. So it's marked done without rerunning. The same question turned up five calendar skills with no evidence yet, which are now in the plan.

Groq: I questioned using Groq at all as soon as we looked at Gemini's plans, and we kept going with it. After run 1, photos moved to Gemini, and now Groq only reads printed PDFs. If a manager asks why I use two AI services, I don't have a reason. One reader would also cut the reading section of the walk-through in half. It's on the list to test.

My role: setting the log-writing rules; insisting the walk-through keep the original plain wording; spotting the forks a manager couldn't follow; asking whether a person really approves every row; questioning the full rerun until we found the test set already covered it; asking whether each remaining item is something a real client needs, not just something written down; pressing on why Groq is still in the workflow.

Built with Claude: rewriting the log entries; the walk-through tables; checking the test set for duplicate cases; the plan to finish Week 9.


## Tuesday 12.01.26, afternoon to past midnight — Copilot check, the Driftless demo, and switching the lab off

The goal: finish the Microsoft work before the lab account ends on Dec 8.

Copilot check. Free Copilot in Outlook (it reads "M365 Copilot (Basic)") could see the whole lab inbox. It picked out what needed the owner today, with a reason for each, and wrote a quote reply. But it only answered in the chat: it couldn't save the reply as a draft, quoted no price, and moved or labeled nothing. Its ranking leaned on the labels my Driftless flow had already put on the emails. Claude ran the whole check without stopping, so I asked what I was supposed to learn from it. The answer I can give a client: free Copilot helps you look through your inbox when you ask; the flow handles every email without being asked. I added the real selling point: a build can pull the company's own information, like prices, order records or a customer's past emails, into the reply, so it sounds like someone who knows the customer.

Flow check. One practice email showed the flow still works. It also wrote a reply to a plain question, which we hadn't expected. I chose to empty the inbox, drafts and sent items rather than leave lab clutter on camera: a clean screen shows what happens to the new emails and nothing else.

Before recording, the resend check had never run on a live email. We tested it off camera first: flagged for review, no second reply. Then I recorded the nine shots. I caught that Jill's reply showed 11:12, which would make it look like the flow took 13 minutes to write it; opening a draft re-stamps its time. I replaced the GitHub scroll with a still three-second shot, which is easier than editing. Claude overcomplicated the shots, trying to explain what each email was, even though we were just hitting record, demonstrating for the audience, and pausing. I asked for a plain list: click this, show this, pause OBS.

Last, I turned off Driftless Inbox Triage. It's the only flow that touches the mailbox on its own; the others only run when someone clicks Run.

My role: asking what the Copilot check was meant to teach; naming the personal, company-specific reply as a build's real advantage; choosing an empty inbox; catching the draft timestamp; switching the GitHub shot to a still; checking the weekly report run myself; asking for a plain shot list when Claude overcomplicated the shots.

Built with Claude: the Copilot notes; the flow and resend checks; clearing the mailbox; the shot-by-shot recording; turning off the flow.


## Friday 12.04.26, morning to 11 PM — Finishing Week 9: spending limit, alerts, the review sheet, the runbook, and the demo

The goal: finish the last Week 9 build steps so the paperwork workflow is something a real office could run, then record the demo.

Spending limit. Our AI services are on free plans, so nothing can run up a bill today, but a client's will be paid. The workflow now counts how many files the AI has read each day and holds anything past 200 for a person, with no AI cost. When the first fix for resending a held file didn't work, I kept it from turning into a never-ending build: one simpler fix, two test drops, done. The paid-plan dollar caps at Groq and Google go in the runbook.

Alerts. A second workflow emails the alerts inbox right away if the paperwork workflow crashes, and at 5 PM on weekdays if no files came in, the AI failed, or files were held. We forced an error to prove it, and both emails arrived. Setting up the Gmail app password took an hour of Google's 2-Step setup, far longer than the 10 minutes planned.

The review sheet. The plan said Excel. I asked what a real client would actually get, and why not Google. The answer: a sheet that lives online, where the workflow only adds new rows and never touches what a person typed. Google Sheets fits that, and it keeps working after the Microsoft lab ends December 9; a Microsoft client gets the same build with Excel 365. I chose "approved by" and "approved on" columns in the sheet, because an office manager lives in the spreadsheet, not in n8n. I set a rule that nobody types or reads year-first dates; the sheet shows 12/4/26. A test proved my approval stayed put when new rows arrived.

Writing the runbook turned up a gap: files with problems only went to a log inside n8n, which the office never opens. They now land on an exceptions tab in the same sheet, with the reason and a "handled by" column. When I asked for a double-check of the office's daily steps, it caught three more things: changed invoices could be paid twice, statements need nothing entered, and AI failures just need resending. I asked who the runbook was written for when a line said "tell the client"; it's for the office, so that line was rewritten.

Rebuilding a failure from the record. From run 1's log and saved run alone, we found why Jane's photographed work order went to a person: the AI wrongly saw two documents, and it also misread the year, which by itself would have made the photo look like a changed version instead of a resend. I asked whether I had written the date wrong on the sheet. I hadn't; the photo says 2026.

Data terms. For Gemini, real client paperwork needs the paid plan. On the free plan Google may use and human-review what's sent, and its own terms say not to send personal information. I asked for Groq's terms to be checked too, rather than parked: it doesn't train on what's sent, and its troubleshooting copies can be turned off.

The two low-value calendar items: the person-judged scorer is covered by my run 1 review, and the Codex comparison was a staged drill, so it's dropped. The real skill, reading a code change before it's saved, goes into Week 10, and trying Codex goes after Week 12.

I explained the four new pieces back from the walk-through. Then the demo. I picked the handwritten sheet with the most writing, since showing off the hardest reading makes the strongest video, and dropped one whose margin note would have needed explaining. I caught that a quick signature, even signed as a made-up name, is my own handwriting, so only the blacked-out copies go on camera. The sheet was too small to read on video, so I zoomed in and reshot those parts. About 15 minutes of footage for a one-minute film.

My role: deciding a real office gets an online sheet, not a script on a laptop, and choosing Google over an expiring Microsoft account; putting the approval in the spreadsheet where the office works; the date rule; stopping the held-file fix from growing; asking who the runbook was for; asking for Groq's terms now, not later; asking whether I wrote the date wrong; the double-checks that found the payment and statement gaps; choosing the demo sheet and keeping signatures off camera; zooming and reshooting.

Built with Claude: the daily limit, the alerts workflow, the review sheet and exceptions tab, and their tests; the Google and Gmail connections; the runbook; the incident note; the terms research; the walk-through update; the demo record.
