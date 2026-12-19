# Prompt v1.5 runs: log

Same method as runs/v1.1/run-log.md: each file is the app's answer word for word, read from the page with its formatting written as plain marks.

| Run | App and account | Model shown | Chat type | When | Paste check | Answer saved (SHA-256, first 16) |
|---|---|---|---|---|---|---|
| copilot-meeting-1.md | Microsoft Copilot, free personal account | Auto (the default) | Temporary chat | 12/19/26, about 12:55 AM | Message box matched paste-v1.5-meeting-1.txt (SHA-256 2720f04ea3a7a03d) | a19e1016807590bd |

Meeting 1 in Copilot across versions (characters; key points / decisions / to-dos / still open / check lines): v1.1 10,676 (15/13/18/6/15); v1.2 5,893 (10/10/12/3/10); v1.3 5,311 (12/4/13/3/11); v1.4 3,916 (7/0/13/2/4); v1.5 3,918 (8/3/13/2/6).
v1.5: Decisions are back (three team-wide decisions), length held. Still there: van 7 and the EPA expiry appear as key points beside their to-dos; two SENSITIVE flags that don't fit rule 5; an "END" line. Each version was run once, so small differences between v1.4 and v1.5 may be run-to-run variation.

| Run | App and account | Model shown | Chat type | When | Paste check | Answer saved (SHA-256, first 16) |
|---|---|---|---|---|---|---|
| copilot-meeting-1-run2.md | Microsoft Copilot, free personal account | Auto (the default) | Temporary chat | 12/19/26, about 1:00 AM | Same paste file (SHA-256 2720f04ea3a7a03d) | a804c0729246b66f |

Run 2, to separate Copilot's own variation from the prompt's effect (Josh, 12/19/26). Run 2: 4,089 characters (7/4/13/2/5).
- Same in both runs: all 13 to-dos with the same owners and dates; Fifth Street Unclear; van 7 on Friday with the change noted; no health or family details; decisions present; the same two Still open items; the same two SENSITIVE flags.
- Different between runs: van 7 and the EPA expiry were key points in run 1 and folded into their to-dos in run 2; the supply-house credit was folded into the parts order in run 1 and a separate to-do in run 2; "Jill can pull techs" was a to-do in run 1 and a decision in run 2; run 1 ended with an "END" line.
- Read: the small differences are Copilot's variation (which section a borderline item lands in), not the prompt. The two SENSITIVE flags come from the prompt: rule 5's "pay" catches the paid-training reminder, and "a problem with one person's work" catches the repeat callback after John's repair.
