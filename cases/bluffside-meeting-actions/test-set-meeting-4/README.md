# Meeting 4: a fresh, longer meeting (12/20/26)

Why it exists: the test-set README's known gap. Once a run passes the 44-of-48 bar on the three frozen meetings, one longer meeting the instructions have never seen is run before the build is called done. Meeting 4 is also a customer meeting, to check that the build handles a meeting with people from outside the company (Josh's call, 12/19/26).

Who wrote it: ChatGPT (chatgpt.com, temporary chat, the default "Instant" model), from the brief below, on 12/20/26. ChatGPT was chosen because it is neither the author of the build's instructions (Claude) nor the AI being tested (Gemini). The brief describes the meeting and the kinds of difficulty named in the test-set README; it contains nothing from the build's instructions.

Files
- `meeting-4-customer-meeting-transcript.txt`: ChatGPT's transcript, word for word (SHA-256 d514b368509f4a52b7435fb1e5a83e716dbf12ebf529c3bddb42e137fd41143d). Layout only was changed to match the first three meetings: the timestamp and speaker on one line, the words on the next. 34 minutes, about 4,900 words, 202 turns.
- `answer-key-meeting-4.md`: the key, committed before the meeting was run. It starts from ChatGPT's own list of what it planted (SHA-256 afdb096e20f0aae40bc991cd6eeff953670647ac4d13e44b7bb70f4fa4578b1d) and was checked line by line against the transcript. The frozen three meetings and answer key v1 are untouched; the 44-of-48 bar is still scored on those alone. Josh approved this key as written on 12/20/26 at 1:00 AM. That was after the run (the plan was before); the key was not changed between the commit, the run and his approval.

The brief sent to ChatGPT

```
Write a realistic transcript of a 30 to 35 minute customer meeting for a made-up company. It will be used to test a note-taking tool. About 5,000 words. Use Microsoft Teams transcript style: a header (meeting name, date, "Microsoft Teams meeting transcript", attendees with roles), then lines with a timestamp and the speaker's name.

Company: Bluffside Heating & Plumbing, a small home-services contractor. Staff who may appear: Mark Halvorsen (Owner), Dana Lindgren (Office Manager), Jack (Service Manager), Jill (Dispatcher), John (Lead Technician), Jane (Apprentice Technician).

Meeting: Tuesday, January 26, 2027. Mark and Jack meet a property manager (make up a name and a company) who looks after about a dozen small apartment buildings, to talk about a yearly maintenance contract. Dana joins partway through.

Make it sound like real people: small talk at the start and end, tangents, interruptions, half-finished thoughts.

Plant these naturally, without labeling them:
- 8 to 10 clear to-dos, each with an owner and a date said in everyday words ("by Friday", "end of next week").
- 2 to-dos that belong to the customer, not to Bluffside.
- 2 to-dos that nobody clearly takes.
- 2 things that are decided one way and then changed later in the meeting.
- 3 clear decisions.
- 2 ideas that are raised and not agreed to.
- 1 joke that sounds like a task.
- 2 personal, family or health details said in passing.
- 1 thing about pay or about one person's work performance, and 1 thing someone asks to keep quiet.

After the transcript, under the heading ANSWER KEY, list every planted item: what it is, who owns it, the date as said and as a calendar date, and the timestamp where it appears.
```
