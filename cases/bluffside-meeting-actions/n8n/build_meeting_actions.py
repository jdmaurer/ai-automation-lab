"""Builds the two n8n workflows for build 5, "Meeting recap to action items and tasks" (Week 11, 12/19/26).

1. sheet-setup.json     "Bluffside - Meeting sheet setup (one-off)": creates the Google Sheet with two tabs,
                        Manager list (every row the AI found) and Everybody list (only rows the manager marked Team list).
2. meeting-actions.json "Bluffside - Meeting actions": form -> one Groq call -> checks -> rows appended to Manager list.

The AI's instructions are read word for word from instructions-v1.txt. Nothing is sent to anyone: the workflow only
adds rows for a manager to review. The manager's choice (Team list / Manager only / Drop) is made in the sheet.

Run: SHEET_ID=<id from the setup run> python3 build_meeting_actions.py
"""
import json, os, uuid

HERE = os.path.dirname(os.path.abspath(__file__))
SHEET_ID = os.environ.get("SHEET_ID", "1vW05X1tdeDrPm4D64XGIXNPlAZUYtpstp0LyzjmaPrQ")   # created by the setup run, 12/19/26
THINKING = os.environ.get("THINKING", "medium")   # Groq only. Run 1 used low (35 of 48); see runs/
MODEL = os.environ.get("MODEL", "gemini-3.8-flash")   # or openai/gpt-oss-120b (Groq). A name starting "gemini" goes to Google.
GEMINI = {"googlePalmApi": {"id": "9L2f5ojdIQ0LvXHT", "name": "Google Gemini(PaLM) Api account"}}
INSTRUCTIONS = open(os.path.join(HERE, "instructions-v1.txt"), encoding="utf-8").read().strip()
GROQ = {"groqApi": {"id": "LXrfCFEVvItUzLgJ", "name": "Groq account"}}
SHEETS = {"googleSheetsOAuth2Api": {"id": "xgeCKx31xPzqVjxh", "name": "Google Sheets - Kettle Creek Lab"}}
SMTP = {"smtp": {"id": "oIqbR0ED5HuGWnL9", "name": "Gmail SMTP - alerts"}}
SETTINGS = {"executionOrder": "v1", "timezone": "America/Chicago"}


_seq = [0]


def nid():
    # Same ids on every build, so a rebuild doesn't look like a change.
    _seq[0] += 1
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "bluffside-meeting-actions/" + str(_seq[0])))


def node(name, typ, ver, pos, params, **extra):
    n = {"parameters": params, "type": typ, "typeVersion": ver, "position": pos, "id": nid(), "name": name}
    n.update(extra)
    return n


def link(conns, a, b, out=0):
    conns.setdefault(a, {"main": []})
    while len(conns[a]["main"]) <= out:
        conns[a]["main"].append([])
    conns[a]["main"][out].append({"node": b, "type": "main", "index": 0})


# ---------------------------------------------------------------- 1. sheet setup (one-off)
MANAGER_HEAD = ["Added", "Meeting", "Type", "What", "Owner", "Due", "Check before you choose", "Flag",
                "Your choice", "Done"]
MANAGER_WIDTHS = [125, 230, 90, 430, 120, 230, 300, 95, 125, 60]
TEAM_WIDTHS = [230, 90, 430, 120, 230, 60]
# 12/20/26: Done added (staff saw finished to-dos as still open) and the tab renamed Team preview
# (the old name, Everybody list, invited sharing the manager's file).
TEAM_FORMULA = "=QUERY('Manager list'!A:J, \"select B, C, D, E, F, J where I = 'Team list'\", 1)"

SETUP_JS = r"""// One-off: the body that creates the meeting sheet. Two tabs.
// Manager list: every row the AI found, plus two columns only a person fills in (Your choice, Done).
// Team preview: one formula that shows only rows the manager marked "Team list", without the manager's notes,
// so the manager sees what the team's file will show. Never share this file with staff; they get the team file.
const head = __HEAD__;
const bold = (t) => ({ userEnteredValue: { stringValue: t }, userEnteredFormat: { textFormat: { bold: true } } });
const widths = (w) => w.map((p) => ({ pixelSize: p }));
const create = {
  properties: { title: 'Bluffside meeting actions (lab)', locale: 'en_US', timeZone: 'America/Chicago' },
  sheets: [
    { properties: { sheetId: 1001, title: 'Manager list', gridProperties: { rowCount: 1000, columnCount: 10, frozenRowCount: 1 } },
      data: [{ startRow: 0, startColumn: 0, rowData: [{ values: head.map(bold) }], columnMetadata: widths(__MW__) }] },
    { properties: { sheetId: 1002, title: 'Team preview', gridProperties: { rowCount: 1000, columnCount: 6, frozenRowCount: 1 } },
      data: [{ startRow: 0, startColumn: 0, rowData: [{ values: [{ userEnteredValue: { formulaValue: __FORMULA__ } }] }], columnMetadata: widths(__TW__) }] },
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
"""
SETUP_JS = (SETUP_JS.replace("__HEAD__", json.dumps(MANAGER_HEAD)).replace("__MW__", json.dumps(MANAGER_WIDTHS))
            .replace("__TW__", json.dumps(TEAM_WIDTHS)).replace("__FORMULA__", json.dumps(TEAM_FORMULA)))


def http_sheets(name, pos, url, body_expr, **extra):
    return node(name, "n8n-nodes-base.httpRequest", 4.2, pos, {
        "method": "POST", "url": url, "authentication": "predefinedCredentialType",
        "nodeCredentialType": "googleSheetsOAuth2Api", "sendBody": True, "specifyBody": "json",
        "jsonBody": body_expr, "options": {"timeout": 60000}}, credentials=SHEETS, **extra)


setup_nodes = [
    node("Run once to create the sheet", "n8n-nodes-base.manualTrigger", 1, [0, 0], {}),
    node("Describe the sheet", "n8n-nodes-base.code", 2, [240, 0], {"jsCode": SETUP_JS}),
    http_sheets("Create the sheet", [480, 0], "https://sheets.googleapis.com/v4/spreadsheets",
                "={{ JSON.stringify($json.create) }}"),
    http_sheets("Add dropdowns and wrapping", [720, 0],
                "=https://sheets.googleapis.com/v4/spreadsheets/{{ $json.spreadsheetId }}:batchUpdate",
                "={{ JSON.stringify($('Describe the sheet').first().json.format) }}"),
    node("Show the sheet id and link", "n8n-nodes-base.set", 3.4, [960, 0], {"assignments": {"assignments": [
        {"id": nid(), "name": "sheet_id", "value": "={{ $('Create the sheet').first().json.spreadsheetId }}", "type": "string"},
        {"id": nid(), "name": "sheet_link", "value": "={{ $('Create the sheet').first().json.spreadsheetUrl }}", "type": "string"},
    ]}, "options": {}}),
]
setup_conns = {}
for a, b in zip(setup_nodes, setup_nodes[1:]):
    link(setup_conns, a["name"], b["name"])
json.dump({"name": "Bluffside - Meeting sheet setup (one-off)", "nodes": setup_nodes, "connections": setup_conns,
           "settings": SETTINGS, "pinData": {}}, open(os.path.join(HERE, "sheet-setup.json"), "w"), indent=2)

# ---------------------------------------------------------------- 2. the workflow people use
BUILD_JS = r"""// Build the one request sent to the AI. The instructions are word for word from n8n/instructions-v1.txt.
// The weekday is worked out here, by code, so the AI starts its date math from a day that is known to be right.
const INSTRUCTIONS = __INSTRUCTIONS__;
const form = $('Meeting form').first().json;
const s = $('Settings').first().json;
const d = DateTime.fromISO(String(form['Meeting date'] ?? '').slice(0, 10), { zone: 'America/Chicago' });
if (!d.isValid) throw new Error('The meeting date is not a date: ' + form['Meeting date']);
const meetingDate = d.toFormat('ccc L/d/yy');   // like Mon 1/11/27
// A calendar the AI can look dates up in, so it never has to do date arithmetic (run 1 had 12 wrong dates).
// Eight weeks, starting with the Monday of the meeting's week, one week per line.
const monday = d.startOf('week');
const weeks = [];
for (let w = 0; w < 8; w++) {
  const days = [];
  for (let k = 0; k < 7; k++) days.push(monday.plus({ days: w * 7 + k }).toFormat('ccc L/d/yy'));
  weeks.push(days.join(', '));
}
const calendar = "Calendar (look dates up here; don't work them out):\n" + weeks.join('\n');
const transcript = String(form['Transcript'] ?? '').trim();
if (transcript.length < 200) throw new Error('The transcript is too short to be a meeting.');
const user = 'Meeting date: ' + meetingDate + '\n' + calendar + '\nTranscript:\n' + transcript;
// Same instructions and same message for either AI service; only the wrapper differs.
const useGemini = String(s.model).startsWith('gemini');
const str = { type: 'STRING' };
// propertyOrdering keeps the fields in the same order as the example. Without it Gemini wrote them in A-to-Z order
// and ran the due date and the check note into the Owner cell (12/20/26).
const SHAPE = { type: 'OBJECT', required: ['meeting', 'rows'], propertyOrdering: ['meeting', 'rows'], properties: { meeting: str, rows: { type: 'ARRAY', items: {
  type: 'OBJECT', required: ['type', 'what'], propertyOrdering: ['type', 'what', 'owner', 'due', 'check', 'flag'], properties: {
    type: { type: 'STRING', enum: ['Decision', 'To-do', 'Still open', 'Reminder'] },
    what: str, owner: str, due: str, check: str, flag: str } } } } };
const request = useGemini
  ? { systemInstruction: { parts: [{ text: INSTRUCTIONS }] }, contents: [{ role: 'user', parts: [{ text: user }] }],
      // The answer's shape is fixed by a schema, not left to the example: without it Gemini sent a bare list
      // once and a list with a stray bracket once (12/20/26), and both were refused by the check.
      generationConfig: { temperature: 0, responseMimeType: 'application/json', responseSchema: SHAPE } }
  : { model: s.model, temperature: 0, reasoning_effort: s.thinking,   // low, medium or high: how much the AI works it out first
      response_format: { type: 'json_object' },
      messages: [{ role: 'system', content: INSTRUCTIONS }, { role: 'user', content: user }] };
return [{ json: { meeting_date: meetingDate, transcript_chars: transcript.length, model: s.model, use_gemini: useGemini, request } }];
"""
BUILD_JS = BUILD_JS.replace("__INSTRUCTIONS__", json.dumps(INSTRUCTIONS, ensure_ascii=False))

CHECK_JS = r"""// Decide whether the AI's answer can be trusted as a COMPLETE list.
// A cut-off or unreadable answer writes nothing: a short list that looks finished is worse than no list.
const r = $input.first().json;
// Two reply shapes: Groq (choices) and Gemini (candidates). Read both into the same three things.
const g = r.candidates?.[0];
const finished = g ? g.finishReason === 'STOP' : r.choices?.[0]?.finish_reason === 'stop';
const answerText = g ? (g.content?.parts ?? []).map((p) => p.text ?? '').join('') : r.choices?.[0]?.message?.content;
const u = r.usageMetadata;
const usage = u ? { prompt_tokens: u.promptTokenCount, completion_tokens: (u.candidatesTokenCount ?? 0) + (u.thoughtsTokenCount ?? 0), total_tokens: u.totalTokenCount }
  : (r.usage ?? {});
const TYPES = ['Decision', 'To-do', 'Still open', 'Reminder'];
const txt = (v) => (v === null || v === undefined ? '' : String(v)).trim();
let problem = '';
let data = null;
if (!finished) {
  problem = "The AI's answer was cut off before it finished.";
} else {
  try { data = JSON.parse(txt(answerText).replace(/^```(json)?\s*/i, '').replace(/```\s*$/, '')); }
  catch (e) { problem = "The AI's answer could not be read."; }
}
// Some models answer with just the list of rows and no wrapper (Gemini did, on the weekly service meeting). Accept both.
if (!problem && Array.isArray(data)) data = { rows: data };
if (!problem && (!data || !Array.isArray(data.rows) || data.rows.length === 0)) problem = "The AI's answer had no rows.";
// Date check, done by code because an AI can write a wrong date that looks right ("Sat 1/21/27" when 1/21/27 is a Thursday).
// Every "weekday M/D/YY" in a row is checked against the real calendar; a mismatch gets a note for the manager.
const dateNotes = (text) => {
  const notes = [];
  const re = /\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*\.?,?\s+(\d{1,2})\/(\d{1,2})\/(\d{2})\b/g;
  let m;
  while ((m = re.exec(text)) !== null) {
    const day = DateTime.fromObject({ year: 2000 + Number(m[4]), month: Number(m[2]), day: Number(m[3]) });
    const shown = `${m[2]}/${m[3]}/${m[4]}`;
    if (!day.isValid) notes.push(`Date check: ${shown} is not a real date. Fix the date.`);
    else if (day.toFormat('ccc') !== m[1]) notes.push(`Date check: ${shown} is a ${day.toFormat('ccc')}, not a ${m[1]}. Fix the date.`);
  }
  return notes;
};
let rows = [];
if (!problem) {
  rows = data.rows.filter((x) => x && txt(x.what)).map((x) => {
    const type = txt(x.type);
    const notes = [txt(x.check)];
    if (!TYPES.includes(type)) notes.push('The AI gave this row a type the sheet does not use.');
    notes.push(...dateNotes(txt(x.what) + ' | ' + txt(x.due)));
    return { type, what: txt(x.what), owner: txt(x.owner), due: txt(x.due),
             check: notes.filter(Boolean).join(' '), flag: /sensitive/i.test(txt(x.flag)) ? 'SENSITIVE' : '' };
  });
  if (rows.length === 0) problem = "The AI's answer had no rows.";
}
return [{ json: { ok: !problem, problem, meeting: txt(data?.meeting) || 'Meeting, ' + $('Build the AI request').first().json.meeting_date,
  rows, model: r.model ?? r.modelVersion ?? '', prompt_tokens: usage.prompt_tokens ?? null, completion_tokens: usage.completion_tokens ?? null,
  total_tokens: usage.total_tokens ?? null } }];
"""

FAIL_JS = r"""// The AI service refused the request or did not answer (too long for the plan, too many requests, or down).
const e = $json.error ?? {};
const msg = (e.message ?? e.description ?? JSON.stringify(e)).toString().slice(0, 300);
return [{ json: { ok: false, problem: 'The AI service did not accept the request. ' + msg, meeting: 'Meeting, ' + $('Build the AI request').first().json.meeting_date } }];
"""

ROWS_JS = r"""// One sheet row per item, in the AI's order. Columns: Added, Meeting, Type, What, Owner, Due, Check, Flag.
// "Your choice" and "Done" are left empty: only a person fills those in.
const a = $json;
const added = DateTime.now().setZone('America/Chicago').toFormat('M/d/yy h:mm a');
const values = a.rows.map((x) => [added, a.meeting, x.type, x.what, x.owner, x.due, x.check, x.flag]);
const n = (f) => a.rows.filter(f).length;
return [{ json: { values, meeting: a.meeting, count: values.length,
  todos: n((x) => x.type === 'To-do'), decisions: n((x) => x.type === 'Decision'),
  flagged: n((x) => x.flag === 'SENSITIVE'), unclear: n((x) => /unclear/i.test(x.owner)),
  bad_dates: n((x) => /Date check:/.test(x.check)),
  prompt_tokens: a.prompt_tokens, completion_tokens: a.completion_tokens, total_tokens: a.total_tokens, model: a.model } }];
"""

MAIL_JS = r"""// Tell the person who looks after this tool that a meeting was not added, so the manager does not have to.
const when = DateTime.now().setZone('America/Chicago').toFormat('ccc LLL d, h:mm a');
const text = [
  `A meeting was NOT added to the Bluffside manager list (${when} Central).`,
  '',
  `Meeting: ${$json.meeting ?? 'unknown'}`,
  `Reason: ${$json.problem ?? 'unknown'}`,
  `Run: ${$execution.id}`,
  '',
  'What it means: no rows were written, and the manager was told to try again.',
  'First checks: was the transcript very long (the AI plan has a size limit per minute)? Then open the run in n8n, Executions.',
].join('\n');
return [{ json: { ...$json, subject: 'Bluffside meeting list: a meeting was not added', text } }];
"""

APPEND_URL = ("=https://sheets.googleapis.com/v4/spreadsheets/{{ $('Settings').first().json.sheet_id }}/values/"
              "{{ encodeURIComponent(\"'Manager list'!A:H\") }}:append?valueInputOption=RAW&insertDataOption=OVERWRITE")

nodes = [
    node("Meeting form", "n8n-nodes-base.formTrigger", 2.2, [0, 300], {
        "formTitle": "Bluffside meeting to-do list (lab)",
        "formDescription": "Synthetic lab data. Paste one meeting's transcript. Every decision and to-do goes on the "
                           "manager list for you to review. Nothing is sent to anyone.",
        "formFields": {"values": [
            {"fieldLabel": "Meeting date", "fieldType": "date", "requiredField": True},
            {"fieldLabel": "Transcript", "fieldType": "textarea", "requiredField": True}]},
        "options": {}}, webhookId="4013a20a-f867-4820-8e2e-09dd8955714d"),
    node("Settings", "n8n-nodes-base.set", 3.4, [240, 300], {"assignments": {"assignments": [
        {"id": nid(), "name": "model", "value": MODEL, "type": "string"},
        {"id": nid(), "name": "thinking", "value": THINKING, "type": "string"},
        {"id": nid(), "name": "sheet_id", "value": SHEET_ID, "type": "string"}]}, "options": {}}),
    node("Build the AI request", "n8n-nodes-base.code", 2, [480, 300], {"jsCode": BUILD_JS}),
    node("List decisions and to-dos (Groq)", "n8n-nodes-base.httpRequest", 4.2, [960, 400], {
        "method": "POST", "url": "https://api.groq.com/openai/v1/chat/completions",
        "authentication": "predefinedCredentialType", "nodeCredentialType": "groqApi", "sendBody": True,
        "specifyBody": "json", "jsonBody": "={{ JSON.stringify($json.request) }}", "options": {"timeout": 120000}},
        credentials=GROQ, onError="continueErrorOutput"),
    node("Which AI?", "n8n-nodes-base.if", 2.3, [720, 300], {"conditions": {
        "options": {"caseSensitive": True, "leftValue": "", "typeValidation": "loose", "version": 3},
        "conditions": [{"id": nid(), "leftValue": "={{ $json.use_gemini }}", "rightValue": "",
                        "operator": {"type": "boolean", "operation": "true", "singleValue": True}}],
        "combinator": "and"}, "options": {}}),
    node("List decisions and to-dos (Gemini)", "n8n-nodes-base.httpRequest", 4.2, [960, 120], {
        "method": "POST",
        "url": "={{ 'https://generativelanguage.googleapis.com/v1beta/models/' + $json.model + ':generateContent' }}",
        "authentication": "predefinedCredentialType", "nodeCredentialType": "googlePalmApi", "sendBody": True,
        "specifyBody": "json", "jsonBody": "={{ JSON.stringify($json.request) }}", "options": {"timeout": 300000}},
        # 5 minutes: Gemini 3.8 Flash took 1 to 4 minutes on the 6 to 17 minute meetings (12/20/26).
        credentials=GEMINI, onError="continueErrorOutput", retryOnFail=True, maxTries=2, waitBetweenTries=5000),
    node("Check the AI's answer", "n8n-nodes-base.code", 2, [1200, 200], {"jsCode": CHECK_JS}),
    node("Note the AI failure", "n8n-nodes-base.code", 2, [1200, 560], {"jsCode": FAIL_JS}),
    node("Complete answer?", "n8n-nodes-base.if", 2.3, [1440, 200], {"conditions": {
        "options": {"caseSensitive": True, "leftValue": "", "typeValidation": "loose", "version": 3},
        "conditions": [{"id": nid(), "leftValue": "={{ $json.ok }}", "rightValue": "",
                        "operator": {"type": "boolean", "operation": "true", "singleValue": True}}],
        "combinator": "and"}, "options": {}}),
    node("Make sheet rows", "n8n-nodes-base.code", 2, [1680, 100], {"jsCode": ROWS_JS}),
    node("Add rows to Manager list", "n8n-nodes-base.httpRequest", 4.2, [1920, 100], {
        "method": "POST", "url": APPEND_URL, "authentication": "predefinedCredentialType",
        "nodeCredentialType": "googleSheetsOAuth2Api", "sendBody": True, "specifyBody": "json",
        "jsonBody": "={{ JSON.stringify({ values: $json.values }) }}", "options": {"timeout": 60000}},
        credentials=SHEETS),
    node("Show what was added", "n8n-nodes-base.form", 1, [2160, 100], {
        "operation": "completion", "respondWith": "text", "completionTitle": "Added to the manager list",
        "completionMessage": "={{ $('Make sheet rows').first().json.count }} rows from {{ $('Make sheet rows').first().json.meeting }} "
                             "are on the manager list: {{ $('Make sheet rows').first().json.todos }} to-dos and "
                             "{{ $('Make sheet rows').first().json.decisions }} decisions. "
                             "{{ $('Make sheet rows').first().json.unclear }} have an unclear owner and "
                             "{{ $('Make sheet rows').first().json.flagged }} are marked SENSITIVE. "
                             "{{ $('Make sheet rows').first().json.bad_dates }} have a date to fix. "
                             "Open the sheet, read each row, and pick Team list, Manager only or Drop. Nothing has been sent to anyone.",
        "options": {}}),
    node("Write the failure email", "n8n-nodes-base.code", 2, [1680, 420], {"jsCode": MAIL_JS}),
    node("Email the failure", "n8n-nodes-base.emailSend", 2.1, [1920, 420], {
        "fromEmail": "jdmaurer Labs Alerts <jdmaurerlabsalerts@gmail.com>", "toEmail": "jdmaurerlabsalerts@gmail.com",
        "subject": "={{ $json.subject }}", "emailFormat": "text", "text": "={{ $json.text }}",
        "options": {"appendAttribution": False}}, credentials=SMTP, onError="continueRegularOutput"),
    node("Show: nothing was added", "n8n-nodes-base.form", 1, [2160, 420], {
        "operation": "completion", "respondWith": "text", "completionTitle": "Nothing was added",
        "completionMessage": "=No rows were added to the manager list. {{ $('Write the failure email').first().json.problem }} "
                             "Wait a minute and try again. The person who looks after this tool has been emailed.",
        "options": {}}),
]
conns = {}
link(conns, "Meeting form", "Settings")
link(conns, "Settings", "Build the AI request")
link(conns, "Build the AI request", "Which AI?")
link(conns, "Which AI?", "List decisions and to-dos (Gemini)", 0)
link(conns, "Which AI?", "List decisions and to-dos (Groq)", 1)
for ai in ("List decisions and to-dos (Gemini)", "List decisions and to-dos (Groq)"):
    link(conns, ai, "Check the AI's answer", 0)
    link(conns, ai, "Note the AI failure", 1)
link(conns, "Check the AI's answer", "Complete answer?")
link(conns, "Complete answer?", "Make sheet rows", 0)
link(conns, "Complete answer?", "Write the failure email", 1)
link(conns, "Note the AI failure", "Write the failure email")
link(conns, "Make sheet rows", "Add rows to Manager list")
link(conns, "Add rows to Manager list", "Show what was added")
link(conns, "Write the failure email", "Email the failure")
link(conns, "Email the failure", "Show: nothing was added")
json.dump({"name": "Bluffside - Meeting actions", "nodes": nodes, "connections": conns, "settings": SETTINGS,
           "pinData": {}}, open(os.path.join(HERE, "meeting-actions.json"), "w"), indent=2)

# ---------------------------------------------------------------- 3. one-off fix, run once on 12/19/26
# The first test run landed in rows 1001-1009 because of the checkbox column (see the note in the setup code).
# This moves those nine rows up under the header, removes the checkboxes and puts the Done dropdown in their place.
FIX_JS = r"""const S = 1001;
const body = { requests: [
  { cutPaste: { source: { sheetId: S, startRowIndex: 1000, endRowIndex: 1009, startColumnIndex: 0, endColumnIndex: 8 },
      destination: { sheetId: S, rowIndex: 1, columnIndex: 0 }, pasteType: 'PASTE_NORMAL' } },
  { updateCells: { range: { sheetId: S, startRowIndex: 1, endRowIndex: 1009, startColumnIndex: 9, endColumnIndex: 10 },
      fields: 'userEnteredValue,dataValidation' } },
  { deleteDimension: { range: { sheetId: S, dimension: 'ROWS', startIndex: 1000, endIndex: 1009 } } },
  { setDataValidation: { range: { sheetId: S, startRowIndex: 1, endRowIndex: 1000, startColumnIndex: 9, endColumnIndex: 10 },
      rule: { condition: { type: 'ONE_OF_LIST', values: [{ userEnteredValue: 'Done' }] }, strict: true, showCustomUi: true } } },
] };
return [{ json: { body } }];
"""
fix_nodes = [
    node("Run once to fix the sheet", "n8n-nodes-base.manualTrigger", 1, [0, 0], {}),
    node("Describe the fix", "n8n-nodes-base.code", 2, [240, 0], {"jsCode": FIX_JS}),
    http_sheets("Move rows up and swap checkbox for dropdown", [480, 0],
                "https://sheets.googleapis.com/v4/spreadsheets/" + SHEET_ID + ":batchUpdate",
                "={{ JSON.stringify($json.body) }}"),
]
fix_conns = {}
for a, b in zip(fix_nodes, fix_nodes[1:]):
    link(fix_conns, a["name"], b["name"])
json.dump({"name": "Bluffside - Meeting sheet fix (one-off, ran 12-19-26)", "nodes": fix_nodes, "connections": fix_conns,
           "settings": SETTINGS, "pinData": {}}, open(os.path.join(HERE, "sheet-fix-12-19-26.json"), "w"), indent=2)

# Keep each Code block as its own file too, so it can be read and syntax-checked without opening n8n.
for fname, js in (("code-describe-sheet.js", SETUP_JS), ("code-build-request.js", BUILD_JS), ("code-check-answer.js", CHECK_JS),
                  ("code-ai-failure.js", FAIL_JS), ("code-sheet-rows.js", ROWS_JS), ("code-failure-email.js", MAIL_JS)):
    open(os.path.join(HERE, fname), "w", encoding="utf-8").write(js)
print(len(setup_nodes), "setup nodes;", len(nodes), "workflow nodes; sheet id:", SHEET_ID)

# ---------------------------------------------------------------- 3. team file (one-off, 12/20/26)
# The Everybody list tab can't be shared safely: anyone who can open a Google Sheet can open every tab, so the
# team would also see the Manager list, private rows included. The team gets its own file instead. One formula
# pulls only the Team list rows across (meeting, type, what, owner, due) and nothing else.
# IMPORTRANGE needs a one-time "Allow access" click in the team file. After that, ANY EDITOR of the team file can
# pull any part of the manager file, so the team must only ever be viewers of it.
# Built at the end of this file, with its own id names, so the ids of the workflows above don't change.
import uuid as _uuid
_tseq = [0]


def tid():
    _tseq[0] += 1
    return str(_uuid.uuid5(_uuid.NAMESPACE_URL, "bluffside-team-file/" + str(_tseq[0])))


TEAM_FILE_FORMULA = ("=QUERY(IMPORTRANGE(\"" + SHEET_ID + "\", \"'Manager list'!A:J\"), "
                     "\"select Col2, Col3, Col4, Col5, Col6, Col10 where Col9 = 'Team list'\", 1)")
TEAM_FILE_JS = r"""// One-off: the body that creates the team's file. One tab, one formula, view-only for staff.
const create = {
  properties: { title: 'Bluffside team list (lab)', locale: 'en_US', timeZone: 'America/Chicago' },
  sheets: [{ properties: { sheetId: 2001, title: 'Team list', gridProperties: { rowCount: 1000, columnCount: 6, frozenRowCount: 1 } },
    data: [{ startRow: 0, startColumn: 0, rowData: [{ values: [{ userEnteredValue: { formulaValue: __FORMULA__ } }] }],
             columnMetadata: __TW__.map((p) => ({ pixelSize: p })) }] }],
};
const format = { requests: [
  { repeatCell: { range: { sheetId: 2001 }, cell: { userEnteredFormat: { wrapStrategy: 'WRAP', verticalAlignment: 'TOP' } },
    fields: 'userEnteredFormat.wrapStrategy,userEnteredFormat.verticalAlignment' } },
  { repeatCell: { range: { sheetId: 2001, startRowIndex: 0, endRowIndex: 1 }, cell: { userEnteredFormat: { textFormat: { bold: true } } },
    fields: 'userEnteredFormat.textFormat.bold' } },
] };
return [{ json: { create, format } }];
""".replace("__FORMULA__", json.dumps(TEAM_FILE_FORMULA)).replace("__TW__", json.dumps(TEAM_WIDTHS))


def http_team(name, pos, url, body_expr):
    return {"parameters": {"method": "POST", "url": url, "authentication": "predefinedCredentialType",
            "nodeCredentialType": "googleSheetsOAuth2Api", "sendBody": True, "specifyBody": "json",
            "jsonBody": body_expr, "options": {"timeout": 60000}},
            "type": "n8n-nodes-base.httpRequest", "typeVersion": 4.2, "position": pos, "id": tid(), "name": name,
            "credentials": SHEETS}


team_nodes = [
    {"parameters": {}, "type": "n8n-nodes-base.manualTrigger", "typeVersion": 1, "position": [0, 0], "id": tid(),
     "name": "Run once to create the team file"},
    {"parameters": {"jsCode": TEAM_FILE_JS}, "type": "n8n-nodes-base.code", "typeVersion": 2, "position": [240, 0],
     "id": tid(), "name": "Describe the team file"},
    http_team("Create the team file", [480, 0], "https://sheets.googleapis.com/v4/spreadsheets",
              "={{ JSON.stringify($json.create) }}"),
    http_team("Wrap and bold", [720, 0],
              "=https://sheets.googleapis.com/v4/spreadsheets/{{ $json.spreadsheetId }}:batchUpdate",
              "={{ JSON.stringify($('Describe the team file').first().json.format) }}"),
    {"parameters": {"assignments": {"assignments": [
        {"id": tid(), "name": "team_file_id", "value": "={{ $('Create the team file').first().json.spreadsheetId }}", "type": "string"},
        {"id": tid(), "name": "team_file_link", "value": "={{ $('Create the team file').first().json.spreadsheetUrl }}", "type": "string"},
        {"id": tid(), "name": "next_step", "value": "Open the link, click cell A1, click Allow access. Share it with staff as Viewer only.", "type": "string"},
    ]}, "options": {}}, "type": "n8n-nodes-base.set", "typeVersion": 3.4, "position": [960, 0], "id": tid(),
     "name": "Show the team file link"},
]
team_conns = {}
for a, b in zip(team_nodes, team_nodes[1:]):
    link(team_conns, a["name"], b["name"])
json.dump({"name": "Bluffside - Team file setup (one-off)", "nodes": team_nodes, "connections": team_conns,
           "settings": SETTINGS, "pinData": {}}, open(os.path.join(HERE, "team-file-setup.json"), "w"), indent=2)
print("team file setup: " + str(len(team_nodes)) + " nodes")


# ---------------------------------------------------------------- 4. one-off fix for the existing files (12/20/26)
# Brings the two files made on 12/19 and 12/20 in line with the setup above: renames the manager file's preview tab,
# adds a sixth column, and puts the new formulas (with Done) in A1 of the preview tab and the team file.
# The last step is test data only: it marks one meeting 4 to-do (sheet row 214) Done, to check Done reaches the team file.
TEAM_FILE_ID = "1EUqbuZKl6m5rN3N9ioU-S37QocnvhHvmlpuZn2quUuw"   # made by team-file-setup.json, 12/20/26


def fix_body(sheet_id, title, formula, width):
    props = {"sheetId": sheet_id, "gridProperties": {"columnCount": 6}}
    fields = "gridProperties.columnCount"
    if title:
        props["title"] = title
        fields = "title," + fields
    return {"requests": [
        {"updateSheetProperties": {"properties": props, "fields": fields}},
        {"updateCells": {"range": {"sheetId": sheet_id, "startRowIndex": 0, "endRowIndex": 1, "startColumnIndex": 0, "endColumnIndex": 1},
                         "rows": [{"values": [{"userEnteredValue": {"formulaValue": formula}}]}], "fields": "userEnteredValue"}},
        {"updateDimensionProperties": {"range": {"sheetId": sheet_id, "dimension": "COLUMNS", "startIndex": 5, "endIndex": 6},
                                       "properties": {"pixelSize": width}, "fields": "pixelSize"}},
        {"repeatCell": {"range": {"sheetId": sheet_id}, "cell": {"userEnteredFormat": {"wrapStrategy": "WRAP", "verticalAlignment": "TOP"}},
                        "fields": "userEnteredFormat.wrapStrategy,userEnteredFormat.verticalAlignment"}}]}


_fseq = [0]


def fid():
    _fseq[0] += 1
    return str(_uuid.uuid5(_uuid.NAMESPACE_URL, "bluffside-show-done/" + str(_fseq[0])))


def fix_http(name, pos, method, url, body):
    return {"parameters": {"method": method, "url": url, "authentication": "predefinedCredentialType",
            "nodeCredentialType": "googleSheetsOAuth2Api", "sendBody": True, "specifyBody": "json",
            "jsonBody": json.dumps(body), "options": {"timeout": 60000}},
            "type": "n8n-nodes-base.httpRequest", "typeVersion": 4.2, "position": pos, "id": fid(), "name": name,
            "credentials": SHEETS}


fix_nodes = [
    {"parameters": {}, "type": "n8n-nodes-base.manualTrigger", "typeVersion": 1, "position": [0, 0], "id": fid(),
     "name": "Run once to show Done"},
    fix_http("Rename preview tab, add Done", [240, 0], "POST",
             "https://sheets.googleapis.com/v4/spreadsheets/" + SHEET_ID + ":batchUpdate",
             fix_body(1002, "Team preview", TEAM_FORMULA, TEAM_WIDTHS[5])),
    fix_http("Add Done to the team file", [480, 0], "POST",
             "https://sheets.googleapis.com/v4/spreadsheets/" + TEAM_FILE_ID + ":batchUpdate",
             fix_body(2001, None, TEAM_FILE_FORMULA, TEAM_WIDTHS[5])),
    fix_http("Test only: mark row 214 Done", [720, 0], "PUT",
             "=https://sheets.googleapis.com/v4/spreadsheets/" + SHEET_ID + "/values/{{ encodeURIComponent(\"'Manager list'!J214\") }}?valueInputOption=RAW",
             {"range": "'Manager list'!J214", "majorDimension": "ROWS", "values": [["Done"]]}),
]
fix_conns = {}
for a, b in zip(fix_nodes, fix_nodes[1:]):
    link(fix_conns, a["name"], b["name"])
json.dump({"name": "Bluffside - Show Done to the team (one-off, 12-20-26)", "nodes": fix_nodes, "connections": fix_conns,
           "settings": SETTINGS, "pinData": {}}, open(os.path.join(HERE, "fix-show-done-12-20-26.json"), "w"), indent=2)
print("show-done fix: " + str(len(fix_nodes)) + " nodes")
