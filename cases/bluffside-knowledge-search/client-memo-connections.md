# Memo: How your AI tools should connect to your systems

To: Mark Halvorsen, Owner, Bluffside Heating & Plumbing
From: Josh Maurer
Date: 12/17/26

Bluffside is a fictitious company and everything here was built and tested on sample data. The findings come from lab builds in December 2026.

## My recommendation

1. Keep the handbook assistant's design: our workflow talks directly to one AI service and sends it only the few handbook sections each question needs. Before real staff use it, move it off my lab laptop to a hosted setup, switch to the AI service's paid plan, and set a monthly spending cap. Expected cost is roughly $30 to $70 a month, nearly all of it hosting (details below).
2. For tools that live inside software you already use (Microsoft 365, Google), start with the software's built-in connectors.
3. Treat MCP connections (a newer way to plug an AI assistant into another company's tools) as something to vet first. Turn on only the tools you need, start read-only, and keep them away from staff or customer details until they've been checked.

## The three ways to connect

A direct connection (often called an API) means our workflow sends each question to the AI service itself. In the lab, this gave the most control. The managers-only file is removed before any search, emergencies are caught by a fixed phrase list even when the AI service is down, and we chose exactly what leaves the building: about three pages of text per question, instructions included. The trade-off is that someone has to maintain it.

A built-in connector is the automation tool's ready-made step for Gmail, Google Sheets or Outlook. It's the fastest to set up, with three catches. Someone has to keep the connections signed in and working. The platform may keep copies of what passes through it: Power Automate, for example, keeps full email contents in its run history for 28 days, visible to anyone with access to the automation. And AI features inside these platforms can carry their own charges.

MCP is a standard plug that lets an AI assistant use another company's tools. In the lab, it plugged in within minutes. Three things to know:
- "Read-only" is the vendor's own label, and nothing in MCP enforces it.
- Everything typed into the tool goes to that vendor.
- Replies are large. One three-sentence answer pulled in about 18 pages of text, which makes costs harder to predict.

The vendor's server and the AI blocked or safely handled every trick we tried. That's good, but it's one day of testing on one vendor.

| | Direct connection | Built-in connector | MCP |
|---|---|---|---|
| Setup effort | Most | Least | Low |
| Control over what leaves Bluffside | Most | Medium | Least |
| Ongoing upkeep | Ours to maintain | Sign-ins and licenses | Re-check the vendor's tools after updates |
| Cost you can predict | Yes, with a cap | Tied to licenses | Hardest: large replies |
| Best for | Your own assistant | Everyday Microsoft and Google tasks | Vetted vendor tools, read-only |

## What it would cost

These are estimates from published prices, checked 12/17/26. A firm quote comes after the hosting choice.

- The AI service: at Groq's current published rates, a typical question costs about a tenth of a cent. At 30 staff asking about three questions a working day, that's roughly $2 a month. Even ten times that use stays near $20.
- Hosting: the workflow tool's own cloud service lists plans at about €24 to €60 a month, depending on volume. Moving the assistant there means changing how its search step runs; the simpler option below avoids that.
- Sign-in: staff already have work accounts, so no new licenses are expected.
- Prices change. Groq more than doubled part of its price in early December 2026, which is why the cap matters.

## Other things to know before going live

- Why not stay on a free AI plan? Free plans come with terms. Google's free Gemini plan, for example, may use what's sent to improve its products, with human review. That's fine for sample data and not for staff questions.
- A simpler option exists while the handbook is small: skip the search step and give the AI the whole handbook each time. In testing it scored about the same (49 vs 52 of 60 questions) and costs about 3.5 times as much per question, still only a few dollars a month. Search would earn its keep as the handbook grows.
- Who's asking has to come from sign-in. In the lab, anyone could pick "manager" on the form. In real use, the role comes from the person's work account.
- Questions worded differently from the handbook can be missed. "Boot allowance" didn't find the boots policy. A fix has been checked but not turned on; the pilot will show whether it's needed.
- AI models get replaced over time. Before switching to a new one, re-run the 60 test questions.

## Next steps

1. Choose the hosting setup, the paid AI plan and a monthly cap.
2. Connect staff sign-in so roles come from work accounts.
3. Run a 30-day pilot. Dana reviews the question log weekly, including the questions the assistant couldn't answer.
4. Before connecting any vendor's MCP tool, run the same tool check we ran in the lab.
