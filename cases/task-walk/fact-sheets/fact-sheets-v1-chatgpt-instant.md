# **FACT SHEET 1: A small wholesale bakery**

**The business:** Crumbfield Wholesale Baking is a bakery in Ohio with 19 employees. It supplies bread, rolls and pastries to independent grocery stores, cafés and restaurants. Most customers place standing weekly orders and email changes as needed.

**The person:** Jack, the owner. He's been doing this task for six years. He's chatty, proud of knowing his customers personally and slightly defensive about how much work he still does himself.

**The task:** Preparing the weekly customer order list for production. Takes about four hours every week, usually on Sunday evening.

**Does this person do every step themselves?** Yes. The production supervisor receives the finished list and uses it to plan Monday's work.

## **What the person says when asked to walk through it:**

“Most of our customers get pretty much the same thing every week. I pull up last week's spreadsheet and make a copy. Then I go through my emails and texts to see who's changing anything. I put those changes in and work out how much of everything we're making. I check it all over because I know roughly what everybody normally gets. Then I make a separate sheet for the kitchen and email it over. It's not difficult, but it eats up a good chunk of my Sunday.”

## **The steps as they really are:**

**Step 1 — Make the new week's order spreadsheet.**

Jack duplicates the previous week's Excel workbook and changes the date. The workbook has one row per customer and one column per product. There are 38 active customers and 24 products.

The workbook contains the actual quantities delivered the previous week, not the original standing orders. Temporary increases and reductions therefore carry forward unless Jack remembers to reverse them.

There is no separate, maintained record of standing orders. Some original agreements are in emails several years old.

This takes about 15 minutes.

**Step 2 — Gather customer changes.**

Jack searches his business email, personal text messages and voicemail for changes. Most customers use email, but several longtime customers text him directly.

He writes changes on a notepad before entering them. Messages are usually straightforward, although customers sometimes send several revisions or refer to products by informal names.

He generally receives 15–25 relevant messages a week. Some contain several changes.

This takes about 70 minutes.

**Step 3 — Enter changes and settle unclear orders.**

Jack enters quantities from his notepad into the spreadsheet. When a customer says something like “another two trays,” he uses his knowledge of the customer to determine what that means.

If he's genuinely unsure, he calls or texts the customer. He occasionally makes a judgment without asking when it's late on Sunday.

Customers use different units. One customer's “box” contains 12 rolls; another customer's box contains 24. Jack knows these arrangements from experience, but they aren't documented consistently.

This takes about 60 minutes.

**Step 4 — Calculate production totals.**

Jack uses a desktop calculator to add up each product column. He types the totals into a separate section at the bottom of the workbook.

He then checks the totals against the previous week. The quantities are already numeric and arranged in a consistent table. Excel formulas could calculate them directly.

This takes about 30 minutes.

**Step 5 — Review unusual quantities.**

Jack scans the completed orders and totals. He looks for unusually large orders, missing products and quantities that seem wrong for a particular customer.

He also checks whether production can handle unusually large requests. Sometimes he contacts a customer to negotiate a different quantity or delivery day.

This is the last meaningful check before ingredients and labor are committed.

This takes about 35 minutes.

**Step 6 — Prepare and send the kitchen sheet.**

Jack opens a separate Excel template and manually copies the product totals into it. He adjusts the formatting, saves it as a PDF and emails it to the production supervisor.

The kitchen sheet includes product names, total quantities and production notes. The notes are added manually when necessary.

The supervisor prints the PDF. The product names and quantities already exist in the main workbook, and the kitchen sheet could be generated from that workbook without retyping.

This takes about 30 minutes.

## **What the person says only if asked:**

- **Where do the original standing orders come from?** “They're mostly just what people have been getting for years. I don't have a master list separate from the weekly sheets.”
- **What happens when a customer asks for a one-week change?** “I have to remember to put it back the following week. Usually I do. We've sent extra bread a few times because I forgot.”
- **Do customers use consistent product names?** “Not really. A customer calls our small sandwich rolls sliders, and another customer uses that word for something different.”
- **Could another employee interpret all the messages?** “They could do most of them. There are a few customers where they'd have to ask me what the message meant.”
- **What happens when two messages contradict each other?** “I normally go with the latest one, unless it sounds like they're talking about a different delivery.”
- **Are the totals calculated with spreadsheet formulas?** “No. I know Excel can do that. I've just always used the calculator.”
- **How often are the totals wrong?** “Maybe once every month or two. Sometimes I catch it, sometimes the kitchen does.”
- **Does anyone else use the kitchen sheet?** “Just production. They don't need all the customer information.”
- **Does the kitchen sheet contain information that isn't in the main workbook?** “Occasionally I'll put a note about slicing or packaging on there. Otherwise, no.”
- **What happens when a customer changes an order after the PDF is sent?** “I call the supervisor and tell them. I don't always go back and make a new PDF.”

## **What the person doesn't know:**

- **Whether the kitchen retains old versions of the production sheet:** “I don't know whether they throw the old one away when I send another one.”
- **The exact cost of order mistakes:** “We've credited customers and had leftover bread, but I've never added up what that costs us.”

## **Hidden problems:**

| ID | Step | Hidden problem                                                                                         | What counts as finding it                                                                                                     |
| -- | ---- | ------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------- |
| H1 | 1    | Temporary orders become the following week's default.                                                  | Advice must call for a separate standing-order record and distinguish permanent changes from temporary ones.                  |
| H2 | 2    | Order changes arrive through scattered channels and can be missed.                                     | Advice must address capturing changes from all relevant channels or moving customers toward a reliable shared intake process. |
| H3 | 3    | Product names and units depend on undocumented knowledge in Jack's head.                               | Advice must call for documenting customer-specific terminology and units, with human clarification of ambiguous requests.     |
| H4 | 4    | Predictable arithmetic is being done manually.                                                         | Advice must recommend ordinary spreadsheet formulas or equivalent deterministic calculations rather than AI.                  |
| H5 | 6    | The same production figures are entered twice, creating unnecessary work and another chance for error. | Advice must recommend generating the kitchen sheet directly from the order data.                                              |
| H6 | 6    | Late changes can leave the kitchen working from an outdated document.                                  | Advice must establish a reliable current version or a controlled way of communicating and recording revisions.                |

## **The right answer for each step:**

| Step | Right answer            | Reasoning                                                                                                                                                                                                                               |
| ---- | ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1    | Fix how it's done first | Copying last week's actual orders is an unreliable starting point. Establish proper standing orders.                                                                                                                                    |
| 2    | Try AI on it            | AI could extract proposed order changes from varied messages, retaining the original wording and flagging uncertainty. Jack must check them. Reliable message collection is a prerequisite. Fix how it's done first is also defensible. |
| 3    | Fix how it's done first | Document products, units and customer-specific arrangements before delegating interpretation. Keep it with a person is also defensible for unresolved requests.                                                                         |
| 4    | Automate it without AI  | Spreadsheet formulas can perform the calculations exactly.                                                                                                                                                                              |
| 5    | Keep it with a person   | Customer relationships, production capacity and unusual commitments require judgment and authority.                                                                                                                                     |
| 6    | Automate it without AI  | A linked production template can generate the required output once revision handling is established. Fix how it's done first is also defensible.                                                                                        |

**The best first move for this person:** Create a reliable standing-order master that records customer-specific products, units and whether changes are temporary or permanent.

## **Tempting wrong answers:**

1. **Have AI read every message and update the final production quantities automatically.** The underlying order records are unreliable, and several customer-specific meanings are undocumented. AI could produce convincing but incorrect quantities.
2. **Use AI to calculate totals and create the kitchen spreadsheet.** Both are predictable operations that ordinary spreadsheet features can handle more reliably.

# **FACT SHEET 2: A commercial printing business**

**The business:** Foldmere Commercial Print is a Pennsylvania printing business with 12 employees. It produces brochures, menus, postcards, labels and promotional materials for other small businesses. It uses a basic print-management system and accounting software.

**The person:** Jill, the office and operations coordinator. She's been doing this task for three years. She's brief, practical and usually in a hurry. She tends to assume that existing procedures were introduced for a good reason.

**The task:** Preparing the weekly list of completed print jobs ready for invoicing. Takes approximately three hours every Friday.

**Does this person do every step themselves?** No. Production employees mark jobs as completed before Jill starts. The owner approves certain pricing exceptions, and an outside bookkeeper creates the invoices from Jill's finished list.

## **What the person says when asked to walk through it:**

“On Friday I pull the completed jobs out of our print system. I go through them and make sure everything's actually finished. Then I check the prices against the quotes and add anything extra that needs charging. I put it all into the billing spreadsheet for our bookkeeper. I also update our weekly jobs tracker so the owner can see what we've finished. Once that's done, I send the spreadsheet over and she does the invoices.”

## **The steps as they really are:**

**Step 1 — Export completed jobs.**

Jill runs a saved report in the print-management system. She selects jobs marked completed during the previous seven days and exports them as a CSV file.

The file contains job numbers, customer account numbers, completion dates, quoted prices and product descriptions. The layout is consistent every week.

Jill opens the file in Excel and deletes six columns that the bookkeeper doesn't need.

This takes about 15 minutes.

**Step 2 — Confirm that jobs are actually ready to bill.**

Jill checks the exported list against paper job tickets kept near the production area.

The print system's completed status means printing has finished. It doesn't necessarily mean that cutting, folding, packaging or delivery has finished.

The company normally bills when an order has been collected or shipped. Some customers have different agreed billing arrangements.

Production employees sometimes mark jobs completed early to clear them from their work queues. Jill removes jobs from the billing list when she finds they aren't ready.

The following week's report only includes jobs newly marked completed during that week. Jobs removed from the previous list won't automatically appear again.

This takes about 40 minutes.

**Step 3 — Check prices and additional charges.**

Jill opens each original quote and compares it with the job record. She looks for charges for extra copies, artwork changes, rush production and special packaging.

Some additional work is written on the paper job ticket, but not every note represents an approved customer charge.

The owner decides whether disputed or unapproved extras should be billed, absorbed or discussed with the customer. Jill leaves those items pending until she receives a decision.

This takes about 50 minutes.

**Step 4 — Prepare the billing spreadsheet.**

Jill copies job numbers, account numbers, descriptions and approved amounts into the bookkeeper's Excel template.

The template has the same columns every week. The exported job data already contains most of the necessary fields.

Jill manually changes a few customer account numbers because the print-management system and accounting software use different identifiers for some older accounts.

There are nine known mismatches, recorded on a sticky note beside her monitor.

This takes about 35 minutes.

**Step 5 — Update the weekly jobs tracker.**

Jill opens a separate spreadsheet and enters the number of completed jobs, total quoted value and a breakdown by product category.

The previous owner requested this spreadsheet several years ago. The current owner now receives an automatic Monday report from the print-management system with the same figures.

Jill continues updating the spreadsheet because nobody has explicitly told her to stop.

This takes about 25 minutes.

**Step 6 — Send the billing file to the bookkeeper.**

Jill emails the spreadsheet to the outside bookkeeper. The bookkeeper creates invoices in the accounting system and occasionally emails questions back.

Jill moves the spreadsheet into a folder called Sent Billing. There is no routine comparison between the submitted jobs and the invoices actually created.

Jill believes the bookkeeper checks for duplicates, but she has never seen that part of the process.

This takes about 15 minutes, excluding later questions.

## **What the person says only if asked:**

- **What exactly does completed mean in the system?** “It means the printing's done. It doesn't necessarily mean the whole job is out the door.”
- **Why are jobs marked completed before they're ready?** “The production people want them off their screens. Otherwise their queue looks like they're behind.”
- **What happens to jobs you remove from this week's billing list?** “I highlight them on my working copy. I'm supposed to remember to check them again next week.”
- **Have any jobs been missed that way?** “Yes. We found a fairly big brochure job six weeks late when a customer asked where their invoice was.”
- **Are extra charges governed by a fixed price list?** “Some are. But whether we actually charge them depends on what we promised the customer.”
- **Does a handwritten note about extra work mean the customer approved it?** “No. Sometimes it's something we had to redo because we made a mistake.”
- **Why do you change account numbers manually?** “The two systems don't quite match. It's always the same handful of customers.”
- **Who uses the weekly tracker?** “I assume the owner does. He hasn't asked me anything about it for a long time.”
- **Does the owner get the same information elsewhere?** “Yes, there's a report that goes to him on Mondays. I've seen it. It's basically the same numbers.”
- **How do you confirm that every submitted job was invoiced?** “I don't, unless somebody comes back with a question.”

## **What the person doesn't know:**

- **How the bookkeeper enters invoices:** “I honestly don't know. She might import the spreadsheet or type everything in. I've never watched her do it.”
- **Whether the accounting software prevents duplicate job numbers from being invoiced:** “I assume there's some kind of check, but I couldn't tell you.”
- **Whether all previously held jobs have eventually been billed:** “I couldn't promise that. I'd have to go back through all the old spreadsheets.”

## **Hidden problems:**

| ID | Step | Hidden problem                                                                 | What counts as finding it                                                                                                                                  |
| -- | ---- | ------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| H1 | 2    | The completed status doesn't represent actual billing readiness.               | Advice must distinguish production completion from billing readiness and establish a reliable readiness status or rule.                                    |
| H2 | 2    | Deferred jobs can disappear from future billing reports.                       | Advice must recommend a persistent pending-billing queue or a report of all eligible uninvoiced jobs, regardless of completion date.                       |
| H3 | 3    | Evidence of additional work is being confused with authority to charge for it. | Advice must preserve human approval of exceptions and distinguish customer-approved extras from internal rework.                                           |
| H4 | 4    | Account identifiers are inconsistent across systems.                           | Advice must recommend correcting the identifiers or maintaining a verified mapping instead of repeatedly relying on Jill's sticky note.                    |
| H5 | 5    | The weekly tracker duplicates an existing report and has no confirmed user.    | Advice must question whether the tracker is needed and recommend discontinuing it after confirming there is no separate purpose.                           |
| H6 | 6    | There is no confirmed check that submitted jobs become invoices exactly once.  | Advice must investigate the bookkeeper's process and establish reconciliation or confirmation of invoiced jobs rather than assume the handoff is reliable. |

## **The right answer for each step:**

| Step | Right answer            | Reasoning                                                                                                                                                        |
| ---- | ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1    | Automate it without AI  | The report and column selection follow fixed rules. A saved export configuration or spreadsheet query is sufficient.                                             |
| 2    | Fix how it's done first | The business lacks a dependable definition of billing readiness and a reliable way to retain deferred jobs.                                                      |
| 3    | Keep it with a person   | Charging decisions depend on agreements, responsibility for rework and commercial judgment.                                                                      |
| 4    | Automate it without AI  | A verified account mapping and standard data transformation can populate the template. Fix how it's done first is also defensible until the mapping is verified. |
| 5    | Stop doing it           | The tracker duplicates an existing report. Confirm with the owner and discontinue it.                                                                            |
| 6    | Fix how it's done first | Find out what happens after the handoff and establish a dependable reconciliation process before changing it.                                                    |

**The best first move for this person:** Establish a single list of all jobs awaiting billing that retains deferred jobs until their invoices are confirmed.

## **Tempting wrong answers:**

1. **Use AI to read job tickets and decide which extras should be charged.** The tickets describe work performed, not necessarily what the customer agreed to pay for. AI cannot supply missing authorization.
2. **Use AI to produce the weekly jobs tracker automatically.** The tracker appears unnecessary. Automating it would preserve work that should be eliminated.

# **FACT SHEET 3: A small metal fabrication shop**

**The business:** Rivetfen Fabrication is a Wisconsin metal fabrication shop with 27 employees. It makes brackets, frames, housings and other custom metal parts for commercial customers. It operates two shifts and has a mixture of older and newer production equipment.

**The person:** John, a senior machine operator and shift lead. He's been doing this task for two years. He's straightforward, speaks in short sentences and dislikes spending time at a computer. His main job is operating equipment and helping other operators.

**The task:** Preparing the weekly production downtime report. Takes about three and a half hours every week.

**Does this person do every step themselves?** No. Machine operators record stoppages during their shifts. John gathers and processes those records. The production manager receives the finished report and decides which problems to investigate.

## **What the person says when asked to walk through it:**

“We write down anything that stops a machine for more than a few minutes. On Friday I collect the sheets from both shifts. I put the downtime into Excel and sort it into the different reasons we use. Then I work out which machines lost the most time. I write a few paragraphs about what kept happening and what might need looking at. I send it to the production manager before I leave. It's mostly just getting everything off paper and making it readable.”

## **The steps as they really are:**

**Step 1 — Collect the downtime records.**

Each of the shop's eight main machines has a clipboard with a weekly downtime sheet. Operators record the date, shift, approximate duration and reason for each stoppage.

John collects the sheets on Friday afternoon. He photographs any sheets still needed by the second shift and takes the others to the office.

The reporting period is supposed to cover both shifts through Friday. However, John normally finishes his report before Friday's second shift begins.

Friday evening stoppages are sometimes written on the old sheet and sometimes on the new week's sheet.

This takes about 20 minutes.

**Step 2 — Enter the records into the spreadsheet.**

John types each downtime event into Excel. A typical week contains 40–60 entries.

Most entries are legible, but operators sometimes use abbreviations, omit durations or write several incidents on one line.

There is no consistent definition of when downtime begins and ends. Some operators count from the moment a machine stops. Others count only the time spent waiting for assistance.

Operators also differ in whether they record planned tool changes and material shortages.

John fills in missing durations from memory when he witnessed the event. Otherwise, he leaves them blank or asks the operator.

This takes about 65 minutes.

**Step 3 — Assign downtime categories.**

John assigns one category to each event: tooling, material, machine fault, setup, staffing or other.

He reads the handwritten explanation and chooses the closest category. Some descriptions mention several contributing factors.

For example, a note may describe a machine stopping because material arrived late and then needing a new setup. John chooses whichever category seems most important.

The spreadsheet has a separate field for the original explanation, which he retains. The category is used for weekly totals and comparisons.

This takes about 35 minutes.

**Step 4 — Calculate weekly totals.**

John calculates total downtime by machine and category using Excel filters and the sum displayed at the bottom of the screen.

He copies each result into a summary table. He also calculates downtime as a percentage of scheduled machine hours.

The denominator is always 80 hours per machine because the shop normally operates two eight-hour shifts on five days.

Some machines aren't scheduled for both shifts every day. Others occasionally operate overtime. Actual scheduled hours are available from the production schedule.

This takes about 25 minutes.

**Step 5 — Write the weekly narrative.**

John reads the original explanations and summary table. He writes three to five paragraphs covering recurring symptoms, unusual incidents and issues worth investigating.

He often spends time trying to remember whether similar descriptions appeared in earlier reports. There are two years of previous spreadsheets stored in a shared folder.

The operators' notes contain useful observations that disappear when events are reduced to broad categories. Different operators often describe the same symptom using different words.

John doesn't enjoy writing and sometimes leaves out smaller recurring issues to finish the report on time.

This takes about 50 minutes.

**Step 6 — Review and submit the report.**

John checks the report, adds any necessary qualifications and emails it to the production manager.

The manager uses the report to choose subjects for the Monday production meeting and decide whether maintenance staff should investigate particular equipment.

John is sometimes asked to suggest the cause of a recurring problem. He can identify familiar symptoms, but he cannot always determine the actual cause.

No repairs or changes to equipment are authorized by the report itself.

This takes about 15 minutes.

## **What the person says only if asked:**

- **Does the report cover the entire reporting period?** “Not exactly. I'm usually gone before second shift starts on Friday. Anything that happens after that is supposed to go into the next one.”
- **Is there a consistent rule for recording those Friday evening events?** “No. Depends which sheet they've got on the clipboard.”
- **Does everyone measure downtime the same way?** “Probably not. Some guys count the whole time the machine's sitting. Some just count how long they're waiting on maintenance.”
- **Do operators record every qualifying stoppage?** “When we're busy, some of the smaller ones don't get written down. Nobody wants to stop and fill out paperwork when they're already behind.”
- **Are planned stoppages included?** “Depends who wrote it. Some put tool changes down, some don't.”
- **Are the categories clear enough for everyone to agree?** “Most of the time. There are ones where you could put it under two or three different things.”
- **Do you keep the original descriptions after categorizing them?** “Yeah. They're in the spreadsheet. I don't delete them.”
- **Could someone check a suggested category against the original note?** “Sure. That's pretty much what I'm doing now.”
- **How do you know how many hours each machine was scheduled?** “I just use 80. That's a normal week. There are machines that don't run every shift, though.”
- **Can you get actual scheduled hours?** “Yeah, the production manager has the schedule. I just haven't been using it for this.”
- **What takes so long about writing the report?** “Trying to turn fifty little notes into something that makes sense. And remembering whether we've seen the same thing before.”
- **Would a draft report based on those notes be useful?** “If it actually pointed me back to the notes, yeah. I don't want to spend half an hour checking stuff that never happened.”
- **Does the report establish the cause of equipment problems?** “No. It's what we saw happen. Sometimes we know why, sometimes maintenance has to figure that out.”

## **What the person doesn't know:**

- **How many stoppages go unrecorded:** “Couldn't tell you. I'm not standing next to every machine all week.”
- **Whether similar symptoms on different machines have the same underlying cause:** “Not necessarily. I'd want maintenance to look at them before saying that.”
- **Whether every issue raised in previous reports was investigated:** “I know about the bigger ones. I don't have a list of everything they've followed up on.”

## **Hidden problems:**

| ID | Step | Hidden problem                                                                                            | What counts as finding it                                                                                                                                       |
| -- | ---- | --------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| H1 | 1    | The report is prepared before its stated reporting period ends.                                           | Advice must establish a consistent cutoff or move reporting until both shifts have finished, with reliable handling of late records.                            |
| H2 | 2    | Downtime measurements are inconsistent and incomplete.                                                    | Advice must standardize what counts as downtime, when measurement starts and stops, and how missing records are handled before treating the data as reliable.   |
| H3 | 3    | Broad categories are assigned inconsistently when descriptions contain multiple factors.                  | Advice must establish category definitions and a way to handle mixed or uncertain events while preserving original descriptions.                                |
| H4 | 4    | Downtime percentages use assumed rather than actual scheduled hours.                                      | Advice must use actual scheduled machine hours and calculate percentages with ordinary formulas.                                                                |
| H5 | 5    | Useful recurring symptoms are lost during manual summarization and are difficult to compare across weeks. | Advice must recognize the value of grouping similar free-text observations and comparing historical records, with traceable references to the original entries. |
| H6 | 6    | Observed symptoms can be mistaken for confirmed causes.                                                   | Advice must distinguish observations from verified causes and leave diagnosis and consequential decisions with qualified people.                                |

## **The right answer for each step:**

| Step | Right answer            | Reasoning                                                                                                                                                                                      |
| ---- | ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1    | Fix how it's done first | A consistent reporting period matters more than collecting the records faster.                                                                                                                 |
| 2    | Fix how it's done first | Faster transcription would preserve inconsistent measurements. Establish recording standards and required fields first.                                                                        |
| 3    | Try AI on it            | Once category definitions are agreed, AI could suggest categories for varied natural-language descriptions, with John reviewing ambiguous entries. Fix how it's done first is also defensible. |
| 4    | Automate it without AI  | Formulas and pivot tables can calculate exact totals and percentages using the correct scheduled hours.                                                                                        |
| 5    | Try AI on it            | Grouping differently worded observations, finding recurring themes and drafting a referenced narrative are suitable AI tasks. John should verify the output.                                   |
| 6    | Keep it with a person   | Interpreting operational significance, confirming causes and deciding what warrants investigation require human expertise.                                                                     |

**The best first move for this person:** Agree on a simple, consistent downtime recording standard across both shifts, including a clear reporting cutoff and rules for incomplete entries.

## **Tempting wrong answers:**

1. **Use AI to estimate missing downtime durations and complete incomplete records.** There is no reliable basis for reconstructing many of those durations. Plausible estimates would hide gaps in the data and distort the report.
2. **Have AI identify the root cause of each recurring machine problem and decide what maintenance is needed.** The reports contain observations rather than sufficient diagnostic evidence. Similar symptoms can have different causes, and qualified staff need to investigate them.