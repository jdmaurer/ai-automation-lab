# Team file test (12/20/26, afternoon)

Why: the Everybody list tab couldn't be shared safely. Anyone who can open a Google Sheet can open every tab in it, so staff given the manager's file would also see the Manager list, pay and performance rows included (found while double-checking the runbook; Josh chose to fix it). Fix: a separate file, "Bluffside team list (lab)" (id 1EUqbuZKl6m5rN3N9ioU-S37QocnvhHvmlpuZn2quUuw), created by team-file-setup.json. One formula in A1 pulls only the Team list rows from the manager file: meeting, type, what, owner, due.

How it was tested:
1. team-file-setup.json was run once in n8n (workflow "Bluffside - Team file setup (one-off)").
2. test-choices.json set "Your choice" on the 24 meeting 4 rows (sheet rows 204 to 227), the way a manager might: Team list on 19, Manager only on the Maple Court sale and the shutoff sheet, Drop on the unit-number cleanup and the temperature monitors, no choice on the Steve reminder.
3. The team file was opened in Josh's Chrome and connected to the manager file with Google's one-time "Allow access" (Claude did this, as part of the approved fix).
4. The team file was read through Google Drive as CSV.
5. test-one-change.json moved the 24-hours-notice reminder (row 226) from Team list to Manager only; the team file was reloaded and read again about 30 seconds later.

The pre-run table was shown to Josh before step 2.

| Check | Expected | Result |
|---|---|---|
| Before connecting | A1 shows an error asking to connect the sheets | Yes: #REF!, "You need to connect these spreadsheets" |
| Columns | Meeting, Type, What, Owner, Due; no check, flag or choice columns | Yes |
| Rows shown | 19: 9 decisions, 9 to-dos, 1 reminder | 19, the right ones (team-file-after-test-choices.csv) |
| Rows not shown | Maple Court sale, shutoff sheet, unit-number cleanup, monitors, Steve reminder, the 203 rows from earlier meetings | None of them appear; no "sale", "confidential", "Unclear" or "SENSITIVE" anywhere in the file |
| One choice changed | The reminder leaves after a reload, within about a minute | Gone on reload, about 30 seconds after the change: 18 rows (team-file-after-one-change.csv) |

Left as they are: the test choices on rows 204 to 227 (the reminder is now Manager only). The rows are synthetic.

What this does not cover:
- Sharing itself wasn't tested with a second Google account. The safety rests on how Google Sheets works: a viewer of the team file sees only what its formula shows and can't open the manager file.
- Per Google's help page for IMPORTRANGE, once access is allowed, any EDITOR of the team file can pull any part of the manager file. Staff must only ever be viewers of the team file. This is in the runbook.
- How fast the team file updates when nobody has it open was not measured; on a reload it was within 30 seconds here.

## Done on the team file, and the preview tab renamed (12/20/26, about 4 PM)

Why: found in the second runbook double-check. Done showed only on the manager's tab, so staff would keep seeing finished to-dos as open. And the manager file's preview tab was still named Everybody list, which invites sharing the manager's file. Josh chose to fix both.

Run once in n8n: fix-show-done-12-20-26.json ("Bluffside - Show Done to the team (one-off, 12-20-26)"). It renamed the preview tab to Team preview, gave it and the team file a sixth column, and put new formulas with Done in A1 of both. Its last step, test data only, marked Rachel's spreadsheet to-do (sheet row 214) Done. The builder now makes new files this way, so a fresh setup matches. The pre-run table was shown to Josh before the run.

| Check | Expected | Result |
|---|---|---|
| Team file columns | Meeting, Type, What, Owner, Due, Done | Yes |
| Team file rows | Still 18 | 18 (team-file-after-show-done.csv) |
| Done on the team file | Only Rachel's spreadsheet to-do | Only that row shows Done |
| Manager file tab name | Team preview | Yes, with the new formula (select B to F and J) |
| New "Allow access" needed | No | None asked for |

Not checked separately: the Team preview tab's rows. It runs the same query on the same data as the team file, which was checked.
