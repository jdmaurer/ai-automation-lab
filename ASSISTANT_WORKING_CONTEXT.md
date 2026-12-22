# Assistant Working Context — Josh Maurer, 12-Week AI Skills Intensive

## Scope

Stable user context, teaching preferences, and closed strategy decisions.

This file is not authoritative for current work state. Always read the live `CURRENT_STATE.md` first. Operational status, exact stopping point, blockers, and next actions belong in the repository and supersede any stale copy here.

## Who Josh is

College professor with a strategy and management background, building toward SME-facing AI implementation advisory, training, and low-code prototyping.

Explicitly not claiming to be a production AI engineer, security specialist, Microsoft tenant architect, or autonomous-agent expert.

## Business context (added 2026-11-06; the marketing-track repo is the master for business decisions)
- The business is Chill & Shine; Brain and Bot is going away. Public work runs under Josh's own name at joshuadmaurer.com.
- On Microsoft and other sign-up forms: title Founder, organization Joshua Maurer, phone is the Google Voice number in the marketing repo (never his personal number).
- Before each build, ask who will use it: Josh's own business (build it for real, e.g. on his website) or a client (build a client demo with a fictitious company that would realistically hire him).
- Example clients: Rivertown Professional Services (lead intake, finished) and Bluffside Heating & Plumbing (Week 7 handbook helper). Spread future examples across industries.

## Repository

Canonical record: `github.com/jdmaurer/ai-automation-lab`

Read first every session:
1. `CURRENT_STATE.md`
2. active case folder under `cases/`
3. relevant course materials and master calendar as needed

Active case: `cases/rivertown-lead-intake/`

## How to work with Josh

- State the purpose and expected result before instructions: what he is about to do, what he should see happen, and why it matters.
- Teach in small pieces alongside the doing. Do not stack a page of explanation before the action.
- Give one instruction at a time by default. Group only routine steps with no decision points.
- Use exact on-screen labels and exact exercise names.
- Explain jargon plainly the first time it appears.
- Read screenshots literally rather than assuming what the interface should show.
- Treat Josh's pushback as useful diagnostic information; he has caught real errors.
- Warn before destructive actions and verify the target first.
- For work that recombines known tools, use case-study mode: state the requirement, ask what he would build, then confirm or correct.
- End important concepts with a short **KEY MESSAGE**.

## Coding teaching method

Teach for understanding, not copying or memorizing syntax.

- Work in small connected steps.
- Before each change, state the goal, expected result, and why the change is needed.
- Explain what each code object is when it appears: table, CTE or temporary result, column, alias, variable, function, value, expression, query, and similar objects.
- Explain how each new object connects to the previous step and at what query/code level it exists.
- Use the exercise's exact names and syntax.
- Do not make Josh retype large code blocks. Ask for small pieces that test understanding.
- During practice, ask Josh to produce the next construct before revealing it.
- Do not hide the answer inside the question or correction unless he is actually stuck.
- After he answers, say plainly whether it is correct. Correct only the specific issue, then continue.
- Once he has reasoned it out correctly, provide the exact copy/paste syntax when useful.
- Explain meaningful punctuation and placement, especially commas, parentheses, brackets, aliases, indentation, and where a line belongs.
- When similar names appear more than once, identify the exact occurrence by location, query level, and purpose.
- Prefer conceptual checks such as "table, column, or value?", "where does this data come from?", and "row filter or group filter?" over rote syntax reproduction.
- Explain difficult ideas at roughly a fifth- to seventh-grade level, with a concrete analogy or simple data-flow sketch when useful.
- When debugging, distinguish syntax/placement errors from logic errors.
- Interleave teaching with doing: explain a little, make one change, check understanding, then continue.
- End important coding concepts with a short **KEY MESSAGE**.

This applies to SQL, Python, JavaScript, APIs, and other programming or technical-code work.

### SQL retrieval rule added 2026-10-11

Do not test Josh on invented table or column names. Supply the relevant schema names and business goal, then test whether he can choose the right SQL family and retrieve the syntax. Separate conceptual understanding from syntax recall. Do not reteach concepts that are already sound just because one command word was missed.

SQL target is operational literacy, not memorization. Josh can read and understand most SQL. Exact syntax gaps exist, especially around constraints and row-changing commands, but only practice syntax the Rivertown build actually needs. Normal reference help is acceptable when the skill being tested is design, supervision, or behavior rather than recall. JOIN logic, WHERE, GROUP BY, COUNT, LIMIT, primary/foreign-key concepts, referential integrity, and 1:N/N:M reasoning are stronger.

### SQL question format rule added 2026-10-15

SQL questions must show every table involved, labeled by name, with primary and foreign keys marked; show the exact row being inserted; and state the goal in one sentence. Define any term (e.g., "enforcing") before asking about it.

### Checks match the read-and-supervise target (added 2026-10-15)

SQL and Python checks show finished code and ask what it does, whether it's correct, what's wrong with it, or what will happen when it runs. Do not ask Josh to write code from a blank or fill in missing lines unless he asks to practice writing. Writing tasks test mastery, which is beyond the program's target.

### Teach before testing (added 2026-10-15)

The 2026-10-15 SQLite build lost about 40 minutes because questions came before teaching. Rules:
- Before asking anything, walk through the real-life purpose (when would this happen?) and what each column or value means, in plain words.
- Never quiz on something not yet walked through step by step. A wrong answer to an untaught question is a teaching gap, not a knowledge gap.
- Before a test runs, give a reading guide for its output: which line is a heading, where an error appears, what no output means.
- Copy boxes hold only commands. Expected output goes in plain text (Josh copied an expected prompt line from a box and ran it).
- Use exact column names ("source_id 9", not "form 9"). Write out primary key and foreign key; do not assume PK/FK abbreviations are read.
- Avoid sample data where different ID columns carry the same values (lead_id 1, 2 next to source_id 1, 2 read as one thing).
- Do not put explanatory notes inside a data table (a "Story" column was read as a real column).
- Park side topics (e.g., a later workflow fix) instead of raising them mid-explanation; each new idea mid-confusion reads as "30 different things."
- Josh reasons from "why." When he questions the logic, answer the why directly and briefly; he often reaches the right design point himself (he independently found the reused-ID gap, threat-model F2).

### Gates are snapshots, not stops (added 2026-10-15)

Gate 1 halted building for two weeks (last build 9/30, coursework only 10/1-10/14) and nearly stopped the program. Rules:
- Score the gate, then keep building. A miss never pauses the program.
- Each miss is assigned to an upcoming build that will close it, with the evidence that will prove it, tracked in CURRENT_STATE.md.
- Only exception: safety (a miss that would leak secrets or real data in the next build). Fix it inside the build, within a day.
- Skill gaps get short, time-boxed bursts (about 30 minutes) inside the build that needs them, at the level the build needs. Josh's target is read and supervise; AI writes the code. Do not train syntax recall that a chatbot would do in seconds.
- Any check uses the same format as the training (the SQL readiness check did not match the DataCamp format, which was a major frustration).
- Always say how a skill connects to the next build (e.g., SQL exists so the Rivertown model can be rebuilt in Dataverse).

### Show it in the tool (added 2026-10-15)

When a concept lives in a tool, send Josh to the screen where he can see it (n8n Executions, the canvas, the table) instead of describing it. Keep each message to a short screen: one picture or small table, then one step or one question. Name side issues when they appear and ask whether to handle now or log; do not silently push them to the end.

### Power Apps directions (added 2026-10-16)

Josh has spent only a few hours in Power Apps; navigation, not the ideas, ate most of the 2026-10-16 time (a column built on the wrong table, then a relationship cleanup). In n8n Claude's directions were seamless; in Power Apps Claude often did not know what was on screen. Rules:
- Use vision first: Claude in Chrome is installed in the blue window. Claude can see only tabs in its own tab group, so Josh works in that tab. Look before each direction; Josh clicks, Claude never does.
- Screenshots and menus: a Claude screenshot briefly takes over the tab and closes any open dropdown. Never look while a menu is open: tell Josh what to pick inside the menu, he picks it right away, says "done", then Claude looks.
- Message format for each step: superseded 2026-10-17 (see "Power Apps directions, revised" below).
- Copy boxes go directly under the line that says to paste. Never several steps with the copy box far below.
- One click per message while navigating. Group only form fields he has filled before (then a small table of box/value works well).
- "Click external_id" means click the name itself. Three ways open a column's panel: click the name; row ⋮ > Edit; select the row, then Edit at the top. The row's ⋮ menu has an "Advanced" that is not the panel's "Advanced options".
- Left-panel trap: when two tables are expanded in Objects, "Columns" can belong to the wrong one. Prefer a path that can't be confused (Overview > Recent items > the table, then the Schema box) and check the breadcrumb.
- Dataverse is slow: after clicking a lookup cell, wait for its list. Errors like "Could not acquire Write lock" may mean the save went through; Refresh and check before retrying.
- Label each recommendation **Build fit** (what this build's rules call for) or **Client fit** (what Claude would do for a real client), and say when they differ.

## Strategy — decided

The authoritative strategy document is the AI Implementation Consultant 12-Week Master Calendar plus its companion tracker. Do not re-litigate its strategy choices.

Sequence:
- platform-agnostic integration fundamentals first
- bounded Microsoft specialization second
- consulting delivery throughout

SQL is load-bearing. The Rivertown build needs a relational model, a unique `external_id + source` rule for idempotency, and duplicate plus invalid-reference tests.

Evaluation and security discipline begins before advanced agent work.

Python is scoped to reading and supervising code, not becoming a software engineer.

MCP comes later, after APIs, auth, evaluation, and Microsoft work.

## Coursework status

- N8N102: complete.
- DataCamp Introduction to SQL: complete.
- DataCamp Intermediate SQL: complete as of 2026-10-05.
- DataCamp Joining Data in SQL: complete as of 2026-10-06.
- DataCamp Introduction to Relational Databases in SQL: complete as of 2026-10-10.
- SQL coursework is complete, and the applied Rivertown SQLite build and tests are done (2026-10-15; Gate 1 #7 re-scored Pass). Evidence: cases/rivertown-lead-intake/sqlite/README.md.

## Session close routine

When GitHub write access is available, update and commit the handoff files directly rather than making Josh manually copy/paste repo edits.

Always check:
1. `CURRENT_STATE.md`
2. current `weekN-log.md`
3. active case `decisions.md` if a design decision was made
4. `n8n-patterns.md` if a new n8n gotcha or course defect was found
5. workflow export and case docs if the build changed
6. commit and push
7. **As part of closeout (added 2026-10-16):** have Josh run `git pull --ff-only` in his local repo the same night, after the final push, so nothing hangs over to the morning. Give the command in the closeout message.
8. **Always paste the next session's kickoff prompt into the closeout message** in a copy box, not only in NEXT_SESSION_START.md. Josh sets up the next chat the night before.

If GitHub was updated remotely, tell Josh to fast-forward the local clone before local repo work continues.

### Power Apps directions, revised (added 2026-10-17)

The 2026-10-17 build ran a full day for half a day of planned work; nearly all of the extra time was message format and navigation, not the ideas. Josh's rules from that session:
- **Format:** the action goes on its own line starting `▶ DO:` (bold does not stand out on Josh's screen; use the ▶ DO marker and caps labels like WHERE, WHY). Then `WHERE:` as a position on the **screen** (top right, middle, lower left, "below and outside the If yes box"); never "on the flow", because "flow" sends his eyes into the workflow. End with a standalone line: `Done: reply d`. No "Screenshot: yes/no" line. No "You'll see" unless it matters for a check.
- **Why only when it matters:** give a short WHY when choosing an operation, a table, a rule, or a value, not for every click. A page of text before a + button is the failure mode; Josh stops reading and misses the important part.
- **Teaching order:** analogy first (fifth-grade), then what we did in n8n, then the Power Automate name. One analogy that landed: homework drop-box (section = source, gradebook list = Source table, same paper turned in twice = duplicate). The library and mailroom analogies landed less.
- **Analogies must say which side is which.** A two-sided analogy ("helper who reads vs writes blind") must map each side to a named action in a table, or it reads as n8n vs Power Automate.
- **Socratic after teaching:** once a piece is taught, ask what he would choose before telling (e.g., A/B choice of operator). One simple question; put it directly under the content it is about, with nothing emphasized in between (he answered the bolded line above the question instead of the question).
- **Explain-back after every major step,** in manager language. He wants to be able to explain each card to a manager and rebuild it himself.
- **Example values must not look like real ones** ("webform" next to "website_form" caused a 10-minute detour). Use obviously wrong values ("section 120").
- **Do not ask him to look back** in a long conversation; repeat whatever he needs in the message.
- **When a card or table opens, describe everything on it at once** (small table of box / value), then give all routine fields in one ▶ DO.
- **Cursor-dependent steps go in one message,** start to finish; never put "reply d" in the middle (going back to the chat moves the cursor out of the box).
- **Terminal commands: one command per message,** with "tell me what you see" directly under it and nothing after.
- **Claude may move its own tab to a page by address** (view-only) to save navigation clicks. Josh clicks every control.
- **Track independent vs with help** in the closeout (he asked for the tally).

Power Automate facts learned 2026-10-17 (older designer, opened from a solution):
- No + above the first action inside a Condition branch. Use the + on an arrow between cards, or design so the new step goes there.
- Steps are a stack: after a Condition the run continues to the next card. A special branch needs Terminate (n8n's dead end needs nothing).
- Paste filters and bodies as one line with `@{...}` expressions; the box converts them to chips. Typing text next to a chip can insert a hidden space.
- The Expression bar accepts only a pure expression (no `@{}`), and with Chrome forced dark mode its cursor is invisible; click the middle and paste.
- Never rename the HTTP trigger: its name is part of the flow's web address.
- Debug from the run record: open the run, click the card, read the exact inputs it sent (found the space bug in two clicks).

### Screen and recording help (added 2026-10-17)
- **When Josh says he can't see something he needs, fix his view first.** During OBS setup he said about five times that he needed to see the OBS frame while sizing windows; Claude kept measuring from screenshots instead. Once a Preview Projector was on his second monitor, he sized both windows in about two seconds. Listen to the pushback the first time.
- **Explain what a button does before asking him to click it** (he asked what Workspaces' Capture does; it only records window positions and closes nothing).
- **Computer-use screenshots hide every window that isn't approved** (VS Code, Word, Terminal were hidden during a check). Don't screenshot in the middle of arranging a layout; ask him to check the OBS preview instead, and release the lock right after any screenshot.
- When copying a request in Postman, say which one to edit (the copy) and why the original stays as the test record.

### Vision at session start (added 2026-10-16)
When the next build happens in Power Apps or Power Automate, the session opens its own tab with Claude in Chrome before the first direction: check the connected browser, open make.powerapps.com in the blue "jdmaurer Labs" window (Claude's own tab group), confirm "Josh Maurer's Environment" in the top right, and tell Josh which tab to work in. If the Claude in Chrome tools are not available in that session, say so at the start; don't guess at the screen.

### Power Apps directions, update (added 2026-10-18)
- **No bold for anything that must stand out.** Josh can't read bold light text; it took him minutes to find a dropdown choice buried in a sentence. Mark with ★ or put it on its own line.
- **Step layout:** each action on its own line naming the box and the exact value ("Approval type → Approve/Reject - First to respond"), with WHERE as a bullet directly under it. Rename comes first in every card's steps (as in n8n). End with a one-line "What we're doing:" (fifth-grade plain) right before "Done: reply d".
- **Give the click-to-insert way, not only code.** Dynamic content panel = n8n's drag-and-drop: the gray heading is the card (`outputs('Card')`), the item is the line (`['body/x']`). Its search box finds items, not headings.
- **Claude in Chrome: always pass the tab ID** on navigate. A navigate without one moved Josh's working tab on 10-18. Use a separate Claude tab for look-ups.
- **Check the flow before saying it works:** the run record shows the failing card's exact error in one line (T8 run 1: assignedTo missing).
- **Plans must leave room for real decisions.** The approval map ran an hour over 25 minutes because the decisions were real; say so in one line instead of rushing. Vague labels (row 8 "first reply to prospect") cost more time than they save; give a concrete example in the first message.
- **Demo recordings:** record the tests themselves, pausing between shots (Josh pauses OBS freely; waits and fixes get cut). Before recording: one app at a time maximized, zoom in, Leads sorted by Created On (newest at the bottom), status column added. No mic in OBS. Caveats don't go in voice-overs (limitations.md holds the gaps); the only line not to cross is saying something happens that doesn't.

Power Automate facts learned 2026-10-18:
- Approvals: "Start and wait for an approval" (type `approval`). Custom Responses gives your own buttons; Outcome holds the clicked text. Answer at Power Automate > Approvals: tick the request, the buttons appear on the top bar (or open it and pick from the dropdown, then Confirm).
- Assigned to: the name picker can display a chip and save empty. Enter the address as an expression (`'name@domain'` in the Expression tab).
- Timeout: card ⋯ > Settings > Timeout, ISO 8601 (PT5M). A timed-out card skips the cards after it; a parallel branch with Configure run after = "has timed out" catches it (red dashed arrow). "has failed" is a separate box.
- Update a row needs the row's own ID (SaveLead's `jdm_leadid`), not external_id.
- Searching `rows` lists all the Dataverse row actions.
- Solution export: Overview > Export (the ⋯ on the Objects page only offers "Switch to classic").
- A new connector in a solution flow adds its own connection reference (Standard approvals).

### Power Apps directions, update (added 2026-11-03)
The Try/Catch session ran about 6.5 hours for a 3.5-hour plan. Josh's rules from it:
- **Every tab change gets its own line:** "Switch tabs: <exact tab title>, at the top of the blue window" (or "Go to Postman"). He spent minutes looking for "Approvals" inside a table because the switch wasn't named.
- **Quotes mean "type this".** Never put button or panel names in quotes ("add an action" got typed into the search box). Anything to type goes in a copy box.
- **Never "the same way as" an earlier session.** Give the clicks from the screen he is on.
- **Baby steps in new places:** one click per message when navigating menus (New > Automation > Cloud flow > Instant took three messages). Short messages; a page of text is the failure mode, but each step still says what it is for in one fifth-grade line.
- **Socratic guesses are single-step only** ("what goes in the box next?"), never "which five of these". When he's rusty, make the call and move on.
- **Before any delete, double-check** what uses it (dependencies, which flows use a connection) and say what's lost; he asked for this explicitly.
- **Demo tables:** sort by a date column, oldest first, so new rows land at the bottom; zoom only as far as the status column still shows.
- **Check the build against the platform before choosing a channel:** the lab tenant has no mailbox; Mail V3 is refused; personal Gmail can't share a flow with Dataverse or Approvals. Approvals works. Ask "what does the client run on?" first.
- When a fix route hits a second wall, stop and offer the proven option (Approvals here) instead of a third workaround.

Power Automate facts learned 2026-11-03 (new designer, opened from a solution, `?v3=true`):
- Scope = a box of cards (`scope`). Drag a whole Condition into a Scope: grab its dark title bar and drop it on the + inside the Scope.
- Rename: click the card's title at the top left of its panel, Ctrl+A, type, Enter (clicking once didn't always take).
- After Save, the side panel sometimes shows empty code (`{"inputs": {}}`) or "Not connected". Refresh the page (it's saved) and reopen the card's Code view to check.
- Code view is the reliable check that a chip (an address in To or Assigned to) really saved.
- A timed-out card fails its container (Condition or Scope), so the run turns red even when a "has timed out" branch handled it. End that branch with Terminate (Succeeded).
- Create an approval doesn't wait (use it as an alert); Start and wait does.
- The new-designer flow list from a solution sometimes opens the classic designer in a new browser tab, outside Claude's tab group.
- Run history rows link to `/runs/<id>`; Claude can read a run by moving its own tab there.

### Working rules, revised (approved by Josh 2026-11-04; these win over any older line here that conflicts)
The comparison-memo session ran about 5.5 hours for a 2-hour plan. Most of the extra time went to rules applied out of context (Josh: "Are you running this because of a silly rule?", about five times), and to wording rounds. Six rules, kept short on purpose (Josh: every extra rule makes the important ones easier to miss):
1. **How builds happen:** Josh describes what he wants, AI drafts the build where the tool allows it (n8n: paste the workflow in; Power Automate: AI gives the steps, or Microsoft's Copilot drafts the flow), and Josh tests, troubleshoots, and owns it. Click-by-click only when a new concept needs teaching.
2. **Use each rule only for what it was made for.** Before applying one, ask what it protects against here; if nothing, leave it out. Don't quote rules or decision numbers at Josh; give the plain reason a client would understand. In client-facing writing, honest limits go in one place (the limits section), not as warnings in every line; a pitch leads with what works. Exception: secrets, real client data, and deleting things always get a brief warning first. Use Build fit / Client fit labels only when the two actually differ.
3. **Sell list:** list capabilities, backed by builds as examples, not exact copies of builds. Delivery steps (trial runs, scope, terms) belong in proposals, not on the menu.
4. **Client writing:** start with what we did for them, then what they need to do; use words the client already knows, so it's easy to understand; describe each option the same way, and say each thing once; for something we can do but left out, say "Can be added", and if we can't do something, say so plainly; check the plan before promising anything "later". Before handing Josh any client document to review, read it once asking: is any line here because of a rule, rather than because it helps the reader? (Added 2026-11-05: four such lines were cut from the memo after review.) The Rivertown comparison memo is the model.
5. **Showing a change:** say where it is (which section), and show the changed text with a few lines before and after it, enough to judge whether it fits; a short paragraph is shown whole. Never "..." in place of the text around a change. Show before and after when wording changes.
6. **Saving work:** push to GitHub when a draft is written, when a piece of work is approved, and at closeout; not after every small edit. (The workspace reset twice on 11-04; the first memo draft was lost because it was never pushed.)

### Message format, update (added 2026-11-06, Copilot Studio session)
Josh closed the session for an hour after a page-and-a-half opening message. What worked once he came back:
- Open with three lines: where we are, the goal, one action. Teaching goes in one or two lines next to the step it explains.
- Every step: one short "What we're doing" line on top, then each step with a bullet under it saying where his eyes go, by the label or the exact text on screen ("the gray text 'Escalating to a representative is not currentl...' in the second card, the one labeled Message, not the Trigger card above it"). "Click the Message card's text" was not enough; he pasted into the wrong box.
- Several simple steps inside one card are fine in one message (Josh's request); navigation into new places stays one or two clicks.
- Check an icon before naming it (zoom or hover the tooltip). A "circle arrow" that was really a square with a + cost a round.
- When he misses something, name exactly which item is missing ("the SYSTEM NOTE question wasn't sent"), not "it isn't in this chat."
- Shift+Home selects only the wrapped visual line. For replacing a long line: click just before its first character, Shift+click just after its last.
- Pass/fail rules in a small table, approved before running; then he pastes the questions and Claude reads the answers from its own tab.
- Two Chrome browsers connect to Claude; Browser 1 is the blue window. If unsure, Claude opens its own tab and checks the signed-in account itself rather than asking Josh which is which.

### Session lessons (added 2026-11-07, Copilot Studio grader + request action)
The day ran about 9 hours for a 4-hour plan. Most lost time was directions, not ideas. Josh's points:
- Look before directing. Read the screen (zoom on the exact boxes) before naming any box or button. Josh: "The whole point of having you in my screen is to make sure you don't give me crappy directions." Two lookalikes cost rounds: the trigger input's name box (left) vs description box (right); "Add new Workflows" card vs the "Workflows" filter chip; "settings page" vs the Settings button.
- One Claude tab per session, closed at closeout. Old tab groups (saved groups on the bookmarks bar) piled up from earlier sessions and confused everything. Check which browser is the blue window by opening one tab and reading the account (Browser 2 on 11-07).
- Open dropdowns and pickers close when Claude screenshots. For menus, ask Josh for a picture.
- No backup plans in the same message. Give one way; if it fails, give the next step then.
- Never quiz before teaching (the key explain-back came before the key was taught).
- When Josh asks "is this real or just for the lab?", answer it straight; it is a good check, not a delay.
- Agent-flow designer facts: @{ } paste turns into chips in Dataverse boxes, not in Condition or Respond boxes (use fx, paste the bare formula). Rename is in the card's ... menu. Code view (... menu) proves what saved. Inputs on the tool page show only when opened from the Tools list.

### Session lessons (added 2026-11-08, Copilot Studio request action + rerun)
About 4 hours 15 minutes for a 1.5-hour plan. Josh's format rules, in his words where possible:
- Each numbered step is ONE action and starts with the thing to click or type ("Click Save", "Rename card"). Details go on an indented line under it. Never two actions or two answers in one line ("say no... say yes" nearly made him send the wrong answer).
- The eyes line comes BEFORE the click and names the screen area first: top-left, top-middle, top-right, middle-left, center, middle-right, bottom-left, bottom-middle, bottom-right. Then the label. Not "your eyes go to what appears after".
- When a step opens a card or panel, give the opening click and the values for that card in the same message, each click on its own numbered line. Don't make him say D after every + button.
- Check once per finished card, not every field. No screenshot to confirm he found a known search result. Screenshots cost his usage.
- He learns by repetition, not by a map. Keep telling him where to click; don't switch to "here's the destination, find it yourself".
- Copy boxes: say exactly where the text goes ("paste into the Evaluation instructions box"). "Box one / box two" meant nothing to him.
- Save draft after each finished card in agent flows. Publish usually saves, but a glitch can drop unsaved work.
- Read the repo notes before directing. Today repeated two known facts: a Condition's second empty row can't be deleted (ignore it), and a tool's Inputs show only when the tool is opened from the Tools list.
- Long chats cost more per message. Offer a closeout and a new chat when the day's main block is done.

Copilot Studio facts learned 2026-11-08:
- Trigger input menu: "Make the field optional/required" names the action, not the current state ("Make the field required" means it is optional now).
- Every "Respond to the agent" card in a flow must have identical outputs, descriptions included, or Publish fails ("schema definitions for actions with same status code must match").
- After a failed publish: "Illegal state: resolveOrgUrl: instanceUrl is undefined". Save draft, F5, Publish. "Recover flow" offers the browser's older copy; skip it if you've saved since.
- An optional trigger input disappears from the agent's tool; add it back with "+ Add input". A tool input the agent asks for reads "no"/"none" as clearing it and re-asks up to twice, then escalates. Don't use optional tool inputs; use a topic with buttons.
- The test pane can stretch over the page (activity trace). The header button "Contract test pane" shrinks it back.
- Evaluate: the graders live behind the test set card's "2 test methods" chip, then the sliders icon on a grader. Rubric box limit 1,500 characters. Microsoft's content filter can block a test row ("ContentFiltered").
- The flow's Test > Manually form refuses a blank required input (even a single space).
- Power Apps table grid: "+N more" adds a column to the view; tick it and Save.

### Session lessons (added 2026-11-08, evening: guide reviews + a lost recording)
About 3 hours of work for a 1.5-hour plan; the recording didn't happen. Josh's points:
- Reviews: one small piece per message, shown already revised (never the original plus "changes I'd make"; he hasn't read it yet). Plain text, no copy boxes for text to review (they scroll sideways). End with: reply "d" to keep, or tell me what to change.
- Before showing a piece, check it yourself against four tests: right reader, accurate (build, screen, sources), professional wording, and would an expert reading the portfolio raise an eyebrow. He asked "double-check" on nearly every piece; that check is Claude's job before showing.
- Check unverified labels on screen instead of flagging them again and again (Claude can move its own tab and read the page). Repeated "not sure" made him worry about the whole document.
- Short messages: the piece, plus one line only if something is unchecked. No usage notes, process notes, or side options stacked on a review message (a five-line message with three directions lost him).
- Know the process from the repo before asking. Demo process: silent screen take (no mic yet); Claude writes where the raw file lives in the demo record and the first-draft voice-over in the marketing repo `scripts/`. The finished video is the marketing track's, weeks later.
- Recording: attach jdmaurer/marketing-track at session start and read `sops/screen-recording-setup.md`. Walk the demo record's pre-recording checklist in order (layout, window fits the OBS frame in the projector, zoom) before shot 1. Tonight's take was lost because shots started without it.
- Client writing: describe what the product does once set up; never promise what it doesn't do. Honest gaps go in limitations as setup steps, not confessions (a service-account question reads as expertise).

Copilot Studio and Power Apps facts learned 2026-11-08 (evening):
- The tool's Enabled switch is on the agent's Tools list (Enabled column). Turning it off leaves handbook answers working.
- Agent tabs: Overview, Knowledge, Tools, Agents, Topics, Activity, Evaluation, Monitor, Channels. Workflows is in the left menu. The flow's Overview shows "28-day run history". No Version history found.
- Channels page: "Not published" on the trial; the publish check warns "Your agent runs tools that use the author's credentials."
- A /channels address bounced back to Overview; the Channels tab works when clicked.
- Power Apps Tables: the Custom chip lists our tables; the table link has no address (href #), so Josh clicks it. The purple search bar at top-middle searches all of Power Apps, not the list.
- (Late 11-08, recording) Josh's recording setup choices are deliberate (he widened the test pane so the chat reads on video). Don't change his setup to dodge a blur; note the blur for the edit instead. Don't suggest F11 mid-setup: it breaks the fitted window and can cover OBS. The demo record's own "must never appear" notes belong in the pre-recording checklist so they're raised before shot 1, not discovered mid-take.


### Session lessons (added 2026-11-09, Bluffside release)
About 1.5 hours of work for a 45-minute plan. Josh's points:
- Review messages: the text under review must stand apart from Claude's notes. Never put Claude's notes in bullets when the piece itself has bullets (he couldn't find the guide's three bullets among eight). Notes are a few plain sentences above; the piece follows under a plain label.
- Open every review piece with one plain sentence saying what it does ("this just marks the to-do as done"). He had to decode a README change that amounted to "remove the to-do line".
- When fixing text he already approved, say so first, show what's in the file now, then the proposal. Showing only the proposal read as "you changed something behind my back".
- Portfolio-facing text (README, limitations) is never written without showing him; decisions.md is internal.
- Check every piece before showing it (reader, accuracy, professional, expert eyebrow). He asked "double-check" on most pieces again.
- In an analogy question, keep the real roles straight: "live environment" vs "client" got mixed, and he heard "the client can never change it".
- Cross-references must make sense to the reader: Dana never sees admin-questions.md, so "admin question 14" meant nothing.
- Limitations: put the reason in the same sentence as the gap, and say when it gets closed.
- Screen areas mean the whole screen, not the part of the page being discussed: a button just above a list in the middle of the screen is middle-left, even if it's the top of that list (Josh lost minutes looking in the real top-left).
- Prompts: when a prompt changes, give the whole prompt again in one copy box, never a replacement piece to splice in (Josh).
- Before a purchase or trial screen, read the whole panel and list what he's agreeing to (term, licenses, worst-case charge, how to stop it); he places the order himself.

Power Apps and Copilot Studio facts learned 2026-11-09:
- Solution export: Overview > Export > "Before you export" (Publish, Next) > possibly "Missing required unmanaged components" (Add to solution) > "Export this solution" (version suggested one higher; Managed (recommended) selected by default; Run solution checker on export checkbox) > green bar > Download. Second export: retype the same version. Checker result shows on Overview, Solution status overview card, about a minute later.
- An agent flow's connection references, created in Copilot Studio, land outside the solution; the export flags them.
- The export carries knowledge files (botcomponents/...file.../filedata, CRLF), topics, the evaluation test set (componenttype 19), the agent flow, and table design without rows.
- A live environment refuses a managed solution with a lower version than the installed one (Microsoft Learn); undo is a corrected forward release. An imported agent must be published before staff can use it (Microsoft Learn).
- Browser 1 was the blue window on 11-09. With folder access granted, Claude can stage files from Josh's Downloads and scan them.

### Browser-guided directions, added 2026-11-12

Josh explicitly wants browser-connected guidance to prevent bad navigation directions:
- Before giving any direction in Power Automate, Power Apps, Copilot Studio, Outlook, or another connected web app, **read the live browser tab first**. Do not ask Josh for a screenshot when the connected tab exposes the needed state.
- If the browser connector cannot expose the actual interactive state, say that plainly before directing; do not guess from memory or documentation.
- Every click instruction must identify the screen region first using one of these labels: **top left, top middle, top right, middle left, middle middle, middle right, bottom left, bottom middle, bottom right**. The region refers to the whole visible screen, not the local panel.
- Then give the exact visible label to click. Example: `WHERE: middle left — Solutions`.
- Read the page again after navigation before giving the next non-routine direction.
- Do not make Josh relay page state that the browser connection can already read. The reason he opened the working tabs to the assistant is so directions are grounded in the live interface.



### Josh's updated browser/build preferences — 2026-11-13 (supersedes conflicting older directions)

- Announce every tab switch before acting or directing. Read the live UI; use compact text/control readings when sufficient, screenshots when visual context is needed.
- Josh is colorblind. Bold alone is not a sufficient action cue. Put the action first with a clear marker (e.g. ▶ CLICK: Save draft), and WHERE on the next line with the whole-screen region and exact label.
- Give routine fields on one card together, in the order displayed. When opening a card, provide its name/table/values together once observed. Use the visible Yes/No labels rather than True/False for Dataverse UI choices.
- The assistant should perform routine navigation, inspection, and repetitive wiring itself. Explain meaningful logic and let Josh focus on decisions and testing. Do not turn field entry into repeated d exchanges or label assisted construction independent.
- After a complete change, explicitly leave time for Josh to Save draft and confirm “We saved your draft flow” before moving on. Microsoft has been slow; do not rush past save checkpoints.
- Check only settings that matter to correctness/current work. An exhaustive field-by-field audit after table creation wasted time; the Message ID key width and choice mappings mattered, redundant routine checks did not.
- After Outlook recovery, a straightforward Publish retry succeeded without connection edits. Josh insisted on it; do not repeat speculative connection repair in the absence of a current failure.

### Added 2026-11-26 (Week 9 build nights and the Copilot plan)

- n8n: Claude drafts the whole workflow as JSON for Josh to paste and check, never click-by-click. When Josh signs Claude into the built-in browser, Claude does the n8n setup and test runs itself and explains what matters.
- Before recommending a course, plan or "skip", check the repo for what is already built AND the week logs' "Independent" / "With help" lines for what Josh actually learned. Built is not learned: Bluffside was built, but Josh did not feel confident in Copilot Studio. Say which files were checked; never recommend from a course outline alone.
- Josh learns a new tool best with a guided interactive course first (DataCamp worked for n8n), then a real build.
- Prediction runs before seeing results (right / wrong / unsure plus a reason) worked well. Seal results until predictions are committed.

### Added 2026-11-30 (run 1 walk-through)

- Pre-run check, done properly: before any test run, read EVERY test file against the prompt and the reader it will go to, field by field. For each scored field ask: does the prompt ask for it in the words actually on the page (company shorthand such as "N/C"), and can that reader see it (a text-only reader cannot see a drawn signature)? List the predictable misses to Josh before running. Missing this cost an hour on Nov 30 (N/C, receipt type, signatures) and is the same mistake as Driftless on Nov 24. Josh's predictions calibrate his judgment; this check is Claude's job, not his.
- When writing instructions for Josh to make test files by hand, spell out every detail the answer key depends on (whose signature, which name). "Signature: scribble" produced technician names where the key assumed a customer.
- Before calling something a design error vs. a test error, check which one the record supports; Josh pushes on this and is usually right.
- The review sheet's purpose: paper in, typed rows out, flags for a person. Additions pass only if they capture a field or flag with a reason; running the process behind the paper (reimbursements, card matching) is out.

### Added 2026-12-01 (writing Josh's week logs)

- Week logs are Josh's personal log, written by Claude so they take minutes, not 90. Josh reviews only lines Claude is unsure of.
- Every entry opens with the goal in one plain sentence, readable in the first few words.
- Josh is the actor: he set the goal, made the calls, caught the problems. Never describe Claude's mistakes in a way that makes Josh look passive.
- Plain English: no node names, JSON, "pinned values" or other build jargon.
- Closing lines are "My role:" (decisions and specific catches, not effort) and "Built with Claude:" (the tasks, not who did them). The old "Independent / With help" lines doubled as a learning tracker; that job now lives in skills-tracker.md, which Claude updates at every closeout (Josh only checks changed rows). Nothing from the old format is lost.
- Don't commit or push Josh-facing wording he hasn't seen. Don't add or remove a practice without discussing it first.
- When moving agreed wording into a new format (a table, a file), keep it word for word; only add, never silently drop.
- Before a run or task that's "written down somewhere," check whether it still has a real-client reason or is already covered; say so before spending time on it.
- Give the honest reason for choices, even "habit, not testing," and say who questioned it.
- When showing a revision, put the original underneath it.

### Added 2026-12-02 (Block A night)

- Josh decides when a session ends. Never call it done or say "you're done for tonight"; when he says close out, do the closeout. He has said this many times.
- Every copy-and-paste item comes as a complete set, in order (To, Subject, Body for each email), directly under the line that says to paste it. One To box above three emails made him scroll back and risk mixing bodies.
- During a recording, give only actions per shot: click this, show this, pause. No explanations mid-shot.
- When Josh asks to do a task now because things are open, do it now.


### Added 2026-12-06 (Josh, Week 10 planning)

- Every prompt, command, path or value Josh will paste goes in a real copy box (a code block with no language tag), so he can click the copy button. Never as plain text in a sentence or paragraph. Applies to prompts for other AIs too.
- Files Josh needs for a step are sent again right at that step, with names that say what they're for, even if sent earlier. He shouldn't have to scroll back and risk picking an older version. When a file changes, send the new version under a new name.

### Added 2026-12-07 (closeout format, Josh)

- At closeout Josh only does two things: run the git pull and copy the next kickoff prompt. The closeout reply is just: one line saying it's done, the git pull copy box, the kickoff copy box. No summaries or lists to read.
- Anything that needs Josh's answer (lines Claude is unsure of, open questions) goes inside the next kickoff prompt as the first item of Block 0, so the next chat asks them one at a time. Never leave questions at the end of a closeout reply.

### Added 2026-12-07

- Pre-run check is now the pre-run table (cases/bluffside-knowledge-search/evaluation/prerun-table/): a script makes one row per must-have piece with the sections exactly as the AI sees them; a separate Claude that hasn't seen the build or results fills it in; check_table.py blocks a run with blank cells. Claude also does its own read alongside (the checker missed rule questions worded like personal-record questions). Josh's kickoff line: "Before any test, show me the pre-run table."
- Skills tracker: the Alone/With help definition at the top of skills-tracker.md is the one rule (revised by Josh today); apply it at every closeout.
- Assume n8n is asleep at the start of every new chat: the first step is starting n8n.cmd.
- When Josh says time or usage is short, do the step yourself in the built-in browser instead of writing directions.
- n8n in the built-in browser: never call n8n's /rest API from page JavaScript (it ends Josh's sign-in). To replace a Code block: open it, focus the editor, Ctrl+A, paste the new code with a synthetic ClipboardEvent (code fetched from raw.githubusercontent.com, the repo is public), then verify line by line by scrolling and pairing gutter numbers with lines (the editor only renders visible lines). Close the panel with a click at the top-left, publish with a version name. Test bench form: click Execute workflow on the bench, then open the bench form's test URL in a second tab (since 12/10/26: http://localhost:5678/form-test/c272bf36-53dc-48ab-9394-3b92b13222bc; it changes whenever the bench is re-pasted, so read it from the form node). Results land in .n8n-files/bluffside (device_bash can read them once the folder is granted).
- One question or one change per message, even when the changes are related; a block of several changes loses Josh.
- When writing a rule, state the principle first and use examples only to illustrate it (Josh's overfitting catch).

### Added 2026-12-08 (evening session into the night)

- Read every file and section the kickoff lists before the first action. On 12/7-8 Claude skipped the working-context sections, called n8n's /rest API from page code, and ended Josh's sign-in; the rule was already written.
- Built-in browser on localhost: the pane can't fill a password on an http address with a port, so Josh signs in himself. To replace a Code block, the CodeMirror view is reachable from page code as document.querySelector('.cm-content').cmTile.view (read doc, compare with the repo, paste with a synthetic ClipboardEvent, check equality and syntax, close with a click at the top-left, publish, reload and compare again). Fill the test bench form with element ids field-0 to field-5 and click Submit. Keep the bench editor in one tab and the form in another. The Ollama address http://127.0.0.1:11434 is approved for the pane. device_bash runs in a separate Linux VM and can't reach the laptop's localhost.
- A 60-case run takes about 7 to 10 minutes; whole handbook about the same time but about 3.5 times the tokens.
- Josh's rule for cheap changes: test it; if it works keep it, if not take it out. Don't freeze out a one-line test for the sake of "frozen."
- Josh asks for double-checks repeatedly; each one must name real gaps or say plainly nothing changed. Check for overfitting (a rule that only fits one test question), for filler written to reassure, and for steps kept only because a rule said so.
- Scoring: identical answers between runs carry the same score, matched by case and answer, never by answer text alone (the same "I don't have that" text is right for one case and wrong for another).

## 2026-12-09
- Josh dictates by microphone. "Grok" in his messages is voice-to-text for Groq (the company that hosts gpt-oss-120b); never correct or explain it. Read any odd spelling as transcription and answer what he meant, without comment. (He has had to raise this about five times in two days.)
- n8n: test-bench runs call the Ask workflow's DRAFT, not its published version. After any publish, check the draft's node count (19 for Ask the handbook) before running the bench. Never double-click on a zoomed-out canvas to open a node; use find for the node's ref first. On 12/10/26 the draft lost "Check answer" right after a publish; restored from version history (Versions > the version's ... menu > Restore version).
- 12/10/26: replacing a whole workflow in the browser works: fetch the JSON from raw.githubusercontent.com at a commit, click empty canvas, Ctrl+A, Delete, then dispatch a synthetic paste event on document with the JSON; wait for autosave, reload and count nodes (Ask 21, bench 10). Pasting gives form triggers a new test URL. Likely cause of the 12/10 lost node: clicks near a node hit its hover toolbar, which has a Delete button; click nodes only by ref from find, never by guessed coordinates.

## 2026-12-17 (Josh, Week 10 finish)

Working rules:
- Worth-it test before recommending any piece of work, every time, before safety or cost checks: what it gets Josh against what the current week still needs, and whether a professor on a hiring committee, a manager or client, and a technical reviewer would expect it or miss it. "The calendar says so" is not a reason by itself; give the real-client reason. On 12/17 Claude answered safety and cost questions about a live run for several rounds before asking whether it was worth doing at all; it wasn't.
- Don't flip a recommendation without saying what new fact changed it. Josh lost trust when Claude flipped twice in a row.
- Never change anything Josh didn't approve, even a "correction" (12/17: Claude changed decision 28 unasked; Josh had everything reset).
- Closeout asks Josh nothing. Write the log and tracker with best guesses; Josh corrects later if he wants. No Block 0 review items in the next kickoff.
- Before anything written in Josh's voice or for a client is shown or committed, reread every line as a professor on a hiring committee, a manager, and a technical reviewer would. The main test: it must not make Josh look like he doesn't know what he's doing. Cut or rewrite lines that fail; don't flag them.
- Client-facing drafts get a "for the reader, or a note for us?" pass before Josh sees them. Lab details go in one labeled "Lab setup" section, roles instead of Josh's name in the body.
- During a screen recording, Josh keeps Claude in a third of the screen: short bullets on the left, actions only, one shot per message, the exact value in a copy box. Before each shot, name the key moment the viewer must see (Josh restarted DEMO-07 because the shot's point wasn't clear).
- Secrets: an API key is never created or shown in Claude's browser pane. Josh creates it in his own Chrome and pastes it straight into the n8n credential.

Tool knowledge:
- Tag pushes from this session fail (connection drops), and GitHub API writes are blocked by the proxy. Commit the release note to releases/<tag>.md; Josh tags from the laptop with git tag -a <tag> -F releases/<tag>.md, then pushes the tag.
- n8n: an Error Workflow must be published before other workflows can select it (otherwise its option is greyed out). Workflow settings changes apply without republishing. Data tables can't hide columns, but columns can be dragged into a new order (display only; the log step writes by column name).
- n8n production forms: after a submit the page sits at /form-waiting/...; reopen the form address, F5 doesn't bring the form back.
- The built-in browser's viewport is about 3x the 800-pixel screenshot frame; to click a canvas node, read its position from page code ([data-test-id=canvas-node], data-node-name) and divide by the ratio.
- Microsoft Power Platform: visiting the solutions page is not activity; opening the environment's own URL (https://joshmaurersenvironment.crm.dynamics.com/) is. The admin center's environment hub page at /manage/environments/<id>/hub loads empty; /environments/environment/<id>/hub works.
- Groq raised gpt-oss-120b to $0.33 in / $0.71 out per million tokens in early December 2026 (Groq models page).


## 2026-12-18 (Week 11 planning): check marketing-track before planning anything

Two repos, one business. jdmaurer/marketing-track (private) holds the business side: offers, prices, site guides, skills. Before recommending any Week 11-12 piece (discovery, ROI, proposal, training, offers, a skill), clone it and check decisions.md, CURRENT_STATE.md, working/open-items.md, working/workflow-review/ and site/guides/. On 12/18 Claude called a discovery skill "the stronger piece" before checking, then had to reverse when the check found the pieces below.

Already built there (count it here; don't rebuild it):
- Workflow review template, working/workflow-review/ (draft 2, 11/16/26; marked done: don't rebuild or re-review). Manager script, meeting guide, step walk (each task step by step, the as-is map), cost worksheet (client's own numbers, labeled estimates), findings, team page, follow-up, notes-prompt.txt (a transcript into a task table, themes, what people want to keep), sample team, preview.html. It covers most of Master Calendar Week 11 Monday (discovery pack) and part of Tuesday (cost). Price: $2,000 list with one workflow built included (D138); founding rate $1,000 for the first three (D139); no standing credit (D140). Never "audit" or "assessment" in public (D96). First run waits for a real client (D124).
- Team AI Map: free, run by the manager, live at joshuadmaurer.com/guides/team-ai-map/, with skills for Claude, ChatGPT, Gemini and Copilot. It is already the free "where could AI help" tool.
- Rollout pre-mortem guide (live); strategy scan (on hold).
- Offer research on about 20 sellers: research/ai-consulting-offers-2026-11.md. They describe deliverables and prices; none in that file shows a sample interview or sample report (not checked beyond that file).
- The seven most-requested builds: research/what-gets-built-2026-11.md, section 4. Six are built here (Bluffside, Rivertown, Driftless inbox, quotes and weekly report, Kettle Creek invoices); the 7th, meeting recap to action items and tasks, is not.

Josh 12/18: a mock interview is not a portfolio piece (a manager wouldn't read one). Week 11 does BOTH builds, meeting notes first, then the discovery skill, and can run long. Claude worried the skill would give away the paid review; Josh overruled: people who would do it all themselves wouldn't hire him anyway, and a free tool that works brings word of mouth.
What is and isn't a repeat (checked 12/18 against the prompts themselves):
- Team AI Map: AI coaches a MANAGER who runs a TEAM meeting; finds repeat tasks, hours, who's open, a two-week test. No step-by-step walk of one task, no build advice. Not a repeat of the skill.
- Workflow review step walk (04-step-walk.md): JOSH sits with one worker, walks one task step by step, calls each step Stop / Fix first / Try AI / Keep. The skill's closest relative: reuse its questions and calls so the method stays one method.
- Discovery skill (new): the AI itself interviews one owner about one process, step by step, then says where AI fits and what kind of build; scored against hidden fact sheets.
- notes-prompt.txt: turns a workflow-review transcript into a task table and step lists, for Josh only. Not the same as the Week 11 meeting-notes build (everyday meetings: decisions, who, by when). Two separate machines (Josh). The marketing track has no matching note pointing back here yet.

## 2026-12-18 (closeout, Week 11 planning)

- The full Week 11 plan is in CURRENT_STATE (Dec 18). It replaces the "both builds" line in the 12/18 section above: there are now a meeting-notes quick win, a thin n8n build 5, the discovery skill, HubSpot on the Rivertown lead intake, then payback, proposal template and rollout kit.
- When the research already answers "who is this for, would they use it, is there a better way?" (Josh's three questions, from the marketing track), look it up and answer it. Don't ask Josh questions the research covers; he didn't pick the build, the research did.
- Don't add process steps on top of agreed rules (12/18: a hand-written baseline for the ROI comparison). Josh: "rules blocking common sense." Slips in an AI build are expected, not exceptions, when a person approves every item.
- Don't call two pieces a repeat from their names or descriptions; compare the actual prompts first (Josh, 12/18). He wants nothing lost because Claude thinks two things are similar.
- Say where a claim comes from (which research file, which run, how strong the evidence) before building on it. A line written in an earlier closeout (such as "Josh's own business would use it") isn't evidence by itself.
- When a recommendation changes, name the new fact that changed it, in one line. On 12/18 several reversals in a row lost Josh; keep replies short and settle one thing at a time.
- Model choice (Josh, 12/18): Fable 5.2 for prompt and skill design from long source material; Opus 5.5 for short, key-scored work (marketing-track D264). ChatGPT can do an independent check by reading this public repo from GitHub.

## 2026-12-18 (late session: the meeting-notes prompt)

Working rules (Josh):
- Say the goal in one plain line before any design talk, and keep it in view: who is this for, and would they actually sit down and use it? Claude went into layouts and approval steps and Josh lost the thread of what the thing was for. When he asks what the goal is, answer in a few lines and check the research before answering.
- Replies were too long by 11 PM ("too much to read at one time"). A double-check result is: the gaps, the changed lines in one copy box, one question. No side-by-side tables unless he asks.
- The pre-run table exists to fix gaps BEFORE the run. Fix every "we never told the AI" gap it finds; leave for the run only what the prompt already says. Never propose running a test with known gaps left in.
- Use common sense on rules, and don't fit a prompt to the answer key. Ask which build a key's mark was written for. The meeting key's Private column belongs to the n8n build (to-dos go on the whole team's task list). In the quick win the notes go to the people who were in the meeting, so nothing they heard is hidden; sensitive work matters get a flag for the sender. Josh's way round a trade-off is a flag, not a hard stop.
- Prompt tests in other AIs: Claude does the pasting itself (about 30 earlier tests were done that way, in the built-in browser). Don't hand Josh the pasting. Mechanical runs and key-scored work go to Opus or Sonnet; Fable is for design. The Week 11 plan line "Josh pastes; Claude scores" (written at the 9:30 PM closeout) is replaced by this.
- n8n at session start: on 12/18 Josh said it was still open (he doesn't sleep the laptop), and Claude confirmed it in the built-in browser instead of having him restart it. The next kickoff's Block 0 says: check the page first; start n8n.cmd only if it doesn't load.

Tool knowledge:
- marketing-track attaches with add_repo (read access) and clones normally.
- A push can be rejected because another chat pushed in the meantime (12/18, 9:33 PM): fetch with --depth=50, rebase onto origin/main, push again.
- Pre-run table for a prompt: cases/bluffside-meeting-actions/quick-win/prerun-table/ (make_table.py builds one row per key item; a separate Claude fills it; check_table.py refuses blanks). The blind pass on 51 rows used about 170,000 tokens; for a recheck after small changes, give the checker only the affected rows.
- Ready-to-paste run files (prompt, date and transcript in one file) save assembling each run by hand; a laptop copy to the clipboard is: Get-Content -Raw -Encoding UTF8 <file> | Set-Clipboard.


## 2026-12-19 (meeting-notes runs; started Fable 5.2, switched to Opus 5.5)

Working rules (Josh):
- Common sense on test size. Before running a planned test set, ask whether anyone would test this kind of thing that way in real life. A meeting-notes prompt gets tried on a couple of meetings, read as the sender, fixed and handed over; twelve runs scored against a 48-item key was testing for its own sake. Keep heavy scoring for builds where a slip costs something (build 5, where to-dos go on a team list).
- Judge output by its reader first: "would the person sending these notes send them after one read?" Score against the key second.
- Say where a claim comes from before building on it. On 12/19 Claude reported what Blazing Zebra guide 3 said from an earlier chat's notes; Josh asked "did you actually read guide 3?" Read the source when a design rests on it (it took a few minutes; folders: Desktop\AI onfo\blazing zebra new and Desktop\blazing zebra, read-only).
- When Josh asks for an honest opinion, give the opinion and the real reason, not options. On 12/19 Claude first said "no risk" in leaving two false flags; the real reason was overfitting (tuning a safety rule on a meeting with nothing to find). Test a safety rule on the case where it must fire before changing its wording.
- Cheap-change rule in practice: change a line or two, run once, keep it only if it works; before a run, say what the line is for and what side effect to watch (v1.4 emptied Decisions; v1.5 fixed it).
- Separate the app's run-to-run variation from the prompt's effect with a second identical run before comparing versions or apps (Josh's call, 12/19).
- When Josh is away and has said to go on: run, save versions as you go, make only small changes that pass a worth-it check, then close out without asking.

Tool knowledge:
- Copilot: the jdmaurer Labs Copilot account closed 12/7/26 (Josh). Use free Copilot at copilot.cloud.microsoft in the orange "Joshua" Chrome window (joshuadmaurer@gmail.com) through Claude in Chrome. Two Chrome browsers can be connected; list_connected_browsers shows which is in use. The Temporary chat button is at the top of the page ("This chat won't be saved or create memories"). The model shows as Auto. Page code can fetch the paste file from raw.githubusercontent.com at a commit and paste it with a synthetic ClipboardEvent into [role=textbox][contenteditable=true]; the reply is in [data-testid=markdown-reply]. Clicks: navigate alone, then batch the rest.
- ChatGPT (built-in browser): open https://chatgpt.com/?temporary-chat=true, then switch "Personalized" (top right) to "Unpersonalized", which ignores memory, plugins and custom instructions; a plain temporary chat still reads memory. Its page blocks fetch to GitHub, so put the text in page code as a string and check its SHA-256 against the file before pasting. A long paste becomes an attachment chip; "Show in text field" puts it in the message box. The model shows as Instant; the reply is in [data-response-body].
- Save each answer word for word as markdown (headings as #, bold as **) and check the saved file's SHA-256 against the page's before committing.


## 2026-12-21 (Task Walk design; Opus 5.5 for the reading, Fable 5.2 for the design)

Working rules (Josh):
- Before any design choice, answer his three questions from the research and his own decisions: who is it for, would they sit down and finish it, is there a better way. When he says "explain it like a fifth grader," he wants to be brought back up to speed on why the thing exists.
- Don't carry a word from a plan line into a design without asking what it's doing there. "Owner" came from the Week 11 plan; the method was always about the person who does the task.
- A caution is said once, where it applies. On 12/21 a "check with your manager" line started spreading across the design and he had to stop it: people can use judgment. A rule from another file (the manager checklist) is not a reason to add a line.
- Don't use a label he hasn't seen as if he knows it ("the Stop rule"). When wording came from an earlier Claude draft that he never confirmed, say so before building on it. The step walk's four calls were Claude's 11/16 draft and still listed as an open question for him.
- Never go into a test predicting a miss (his 12/18 rule; Claude slipped on it again 12/21 with "we can decide then"). Build the whole pre-run table first, fix every gap where the prompt never asks, as a general rule and not one fitted to a sheet, and leave for the run only what the prompt already asks for.
- After a string of double-checks, say plainly when reading has stopped finding things and what only a run can answer.
- Say plainly whether the next step means switching the model in this chat or starting a new chat, and don't start major work at that point. He gets confused when Claude starts running.
- Read the other repo's CURRENT_STATE before answering a question about buying or limits. On 12/21 Claude quoted an older Copilot decision (D156) and missed the 12/10 note and the daily-limit note in marketing-track CURRENT_STATE.

Test design lessons:
- For hidden fact sheets, the test apps never see the sheet, so what matters is that the sheet's writer and the prompt's writer differ. Claude wrote the prompt, so ChatGPT wrote the sheets. Freeze the prompt first.
- Don't ask the sheet writer for the same fields the tool asks about; that plants the hidden problems where the tool looks. Ask what someone watching for a week would notice.
- Write the person's answers to each tool question before any run, and have the blind checker review that script too. The first script was too generous to one person and too stingy with another.
- Counting hidden problems found rewards a tool that complains about everything. Count calls that match the right answer as well, and the tempting wrong answers it gives.
- Changing a prompt after reading the test sheets flatters its score on them. Keep a fresh sheet, written after the prompt is final, for the honest number.

Tool knowledge:
- add_repo with access "push" works for both repos. marketing-track: fetch with --depth=50 and fast-forward before editing; another chat may have closed out since the clone.
- A blind check through a separate Claude on Opus 5.5 (prompt, three fact sheets, the answer script; report only, no file edits) took about 90 seconds and about 120,000 tokens each time.
- ChatGPT's Instant model wrote three usable fact sheets from a 3,800-character brief in one answer. Josh ran it himself and pasted the answer with ChatGPT's copy icon, which keeps the headings and tables as markdown.
- Free Copilot: about six test chats a day on 12/20/26 (marketing-track CURRENT_STATE); tests run in Josh's own Chrome through Claude in Chrome, temporary chat (marketing-track D274). It took a 10,315-character paste on 12/13/26; Task Walk v1.1 is 7,072.

## 2026-12-22 (Task Walk: first runs, then the move to Gemini)

Working rules (Josh):
- "Free Copilot is the weakest tool" was an assumption, never measured. Don't use it as a reason, and don't replace it with another unmeasured ranking (Gemini included). Copilot is one check at the end, never a gate: when it's out, other work goes on.
- When a limit stops work, count the lost evening as a cost, not only the number of runs.
- If Claude promises to check something later, it goes on a list a later chat reads. On 12/6 Claude promised to check for the Copilot Studio extension, on 12/7 another chat talked Josh out of it, and he remembered.

Copilot facts, read on Microsoft's pages 12/21/26:
- No current page names the model for free or paid personal Copilot, or claims paid answers are better. Paid personal plans get "preferred access to AI models during peak times." No page found says free users drop to a lighter model.
- Work accounts with no Copilot license: web only, limits not published. With a license: priority access and work data.
- Microsoft 365 Personal: one month free, then it renews at $99.99 for a year unless canceled (try-prs page); or $6.99 for the first month, then $9.99 a month. The two can't be combined. It must go on the same Microsoft account Copilot uses. "Higher usage than free," no number.
- Free Copilot took 50 messages on the evening of 12/21/26 (19 + 16 + 15) and refused the next; the banner said 6:00 PM. Not a published number. The marketing track shares it.

Tool knowledge (running a scripted chat in Copilot, works in about 5 minutes):
- Open a new tab, copilot.cloud.microsoft/home, click the button named Temporary chat, and paste the prompt from raw.githubusercontent.com at a commit, checking its SHA-256 on the page first.
- A small page script pastes one message, clicks Send, waits until the reply stops changing for 4 seconds, and logs both sides with the reply's HTML. The log is then turned into markdown and its SHA-256 compared with the saved file, so the transcript is exact.
- Click by element name, never by position: a page shift put one click on Upgrade (nothing was bought).
- Advice for Week 11 item 5 (proposal template, client rollout kit): start it in Fable, since it draws on a lot of existing material and the wording matters.

