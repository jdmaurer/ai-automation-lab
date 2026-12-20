// One-off: the body that creates the meeting sheet. Two tabs.
// Manager list: every row the AI found, plus two columns only a person fills in (Your choice, Done).
// Team preview: one formula that shows only rows the manager marked "Team list", without the manager's notes,
// so the manager sees what the team's file will show. Never share this file with staff; they get the team file.
const head = ["Added", "Meeting", "Type", "What", "Owner", "Due", "Check before you choose", "Flag", "Your choice", "Done"];
const bold = (t) => ({ userEnteredValue: { stringValue: t }, userEnteredFormat: { textFormat: { bold: true } } });
const widths = (w) => w.map((p) => ({ pixelSize: p }));
const create = {
  properties: { title: 'Bluffside meeting actions (lab)', locale: 'en_US', timeZone: 'America/Chicago' },
  sheets: [
    { properties: { sheetId: 1001, title: 'Manager list', gridProperties: { rowCount: 1000, columnCount: 10, frozenRowCount: 1 } },
      data: [{ startRow: 0, startColumn: 0, rowData: [{ values: head.map(bold) }], columnMetadata: widths([125, 230, 90, 430, 120, 230, 300, 95, 125, 60]) }] },
    { properties: { sheetId: 1002, title: 'Team preview', gridProperties: { rowCount: 1000, columnCount: 6, frozenRowCount: 1 } },
      data: [{ startRow: 0, startColumn: 0, rowData: [{ values: [{ userEnteredValue: { formulaValue: "=QUERY('Manager list'!A:J, \"select B, C, D, E, F, J where I = 'Team list'\", 1)" } }] }], columnMetadata: widths([230, 90, 430, 120, 230, 60]) }] },
  ],
};
const wrap = (sheetId) => ({ repeatCell: { range: { sheetId }, cell: { userEnteredFormat: { wrapStrategy: 'WRAP', verticalAlignment: 'TOP' } },
  fields: 'userEnteredFormat.wrapStrategy,userEnteredFormat.verticalAlignment' } });
const col = (i) => ({ sheetId: 1001, startRowIndex: 1, endRowIndex: 1000, startColumnIndex: i, endColumnIndex: i + 1 });
const format = { requests: [
  wrap(1001), wrap(1002),
  // Your choice: a dropdown, so nobody has to type the words.
  { setDataValidation: { range: col(8), rule: { condition: { type: 'ONE_OF_LIST',
      values: [{ userEnteredValue: 'Team list' }, { userEnteredValue: 'Manager only' }, { userEnteredValue: 'Drop' }] },
      strict: true, showCustomUi: true } } },
  // Done: a one-choice dropdown. Not a checkbox: a checkbox column puts FALSE in every empty row,
  // and Google then adds new rows below row 1000 instead of under the last meeting (found on the first run, 12/19/26).
  { setDataValidation: { range: col(9), rule: { condition: { type: 'ONE_OF_LIST', values: [{ userEnteredValue: 'Done' }] },
      strict: true, showCustomUi: true } } },
] };
return [{ json: { create, format } }];
