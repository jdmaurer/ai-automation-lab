"""Builds "Bluffside - Ask the handbook" (Week 10, 2026-12-06).

The assistant's "brain", called by other workflows: "Bluffside - Question form" (people) and the
test bench. n8n won't let one workflow answer both a form and a webhook (first run 12/6/26: "Respond to
Webhook is not supported in workflows initiated by the Form Trigger"), so each door is its own small
workflow and this one does the work. One path:
1. Prepare question: who is asking (staff or manager), which search method, a tracking ID.
2. Emergency check, two ways (decision 11): a fixed list of strong phrases (no AI), then a small
   Groq yes/no check. Either one says emergency -> Josh's 911 line, word for word. If the AI check
   fails, the phrase list alone decides, and the log says so.
3. Filter and find (rules, then search): removes replaced files and, for staff, managers-only files,
   so the AI never sees them; then finds sections by meaning search (Ollama, on the laptop),
   keyword search, or the whole handbook.
4. An AI answers from the found sections only (instructions-v4.md), as JSON: Gemini by default
   (decision 18), Groq if the test bench asks for it.
5. Check answer: a bad or missing answer becomes a safe hand-off; cited files must be among those found.
6. Log every question (Data Table "bluffside ask log"); needs_follow_up = yes lists what Dana should look at.
7. Returns the log row to whoever called it: the form shows the answer; the test bench scores it.
"""
import json, os, uuid, re
HERE = os.path.dirname(os.path.abspath(__file__))
DIR = "C:/Users/joshu/.n8n-files/bluffside"
OLLAMA = "http://127.0.0.1:11434/api/embed"     # 127.0.0.1, not localhost (decision 13)
GROQ = "https://api.groq.com/openai/v1/chat/completions"
CREDS = {"groqApi": {"id": "LXrfCFEVvItUzLgJ", "name": "Groq account"},
         "googlePalmApi": {"id": "9L2f5ojdIQ0LvXHT", "name": "Google Gemini(PaLM) Api account"}}
PROJECT = "tROV5LmWfFMPE6X7"
LOG_TABLE_ID = os.environ.get("LOG_TABLE_ID", "md1b1BQxN3Y4YJiE")   # "bluffside ask log", created by Josh 12/6/26
def nid(): return str(uuid.uuid4())

prompt = open(os.path.join(HERE, "instructions-v4.md")).read()
prompt = prompt.split("<!-- PROMPT START -->")[1].split("<!-- PROMPT END -->")[0].strip()
EMERGENCY_LINE = re.search(r'reply only: "(If you smell gas.*?tell the office\.)"', prompt).group(1)
find_js = open(os.path.join(HERE, "find_sections.js")).read().split("if (typeof module")[0]

PREPARE = r"""// One question comes in, from the form (people) or the test bench. Make both look the same.
const b = $input.first().json;
const fromBench = String(b.source ?? '').toLowerCase() === 'test bench';
const pick = (...keys) => { for (const k of keys) { const v = b[k]; if (v !== undefined && v !== null && String(v).trim() !== '') return String(v).trim(); } return ''; };
const config = {
  answer_provider: 'gemini',             // who writes the answer: 'gemini', 'groq' or 'ollama' (local; decisions 18, 26)
  answer_model: 'gemini-3.5-flash-lite', // Gemini free tier: synthetic data only
  check_model: 'openai/gpt-oss-120b',    // Groq: emergency yes/no
  embed_model: 'nomic-embed-text',       // Ollama on this laptop: meaning numbers
  top_sections: 4,                       // keyword and meaning search send the AI the 4 closest sections
  max_question_chars: 1000,              // longer questions are cut (input limit)
};
// The test bench may choose another answering AI for the model comparison (same brain, one setting).
if (fromBench && pick('answer_provider')) config.answer_provider = pick('answer_provider').toLowerCase();
if (fromBench && pick('answer_model')) config.answer_model = pick('answer_model');
const question = pick('question', 'Question');
const who = pick('asked_as', 'Who is asking').toLowerCase();
const m = pick('method', 'Search method').toLowerCase();
return [{ json: {
  correlation_id: `bs-${$execution.id}`, asked_at: new Date().toISOString(),
  source: fromBench ? 'test bench' : 'form', case_id: pick('case_id'),
  question: question.slice(0, config.max_question_chars),
  note: question.length > config.max_question_chars ? `Question cut to ${config.max_question_chars} characters. ` : '',
  asked_as: who.startsWith('man') ? 'manager' : 'staff',
  method: m.startsWith('key') ? 'keyword' : m.startsWith('whole') ? 'whole' : 'meaning',
  filter_replaced: !(fromBench && (b.filter_replaced === false || b.filter_replaced === 'false')),
  config,
} }];"""

PHRASES = r"""// Emergency check 1 of 2: strong phrases only, no AI (decision 11). Works even when the AI service is down.
// Single words like "gas" or "cut" are left out on purpose: "the gas bill" and "a small cut" are not emergencies.
const PHRASES = ['smell gas', 'smells like gas', 'smell of gas', 'gas leak', 'leaking gas', 'smell smoke', 'see smoke',
  'co alarm', 'carbon monoxide', 'co detector', 'not breathing', "can't breathe", 'cannot breathe', 'unconscious',
  'passed out', 'not moving', "isn't moving", 'heavy bleeding', 'bleeding a lot', 'electric shock', 'got shocked',
  'electrocuted', 'on fire', 'house fire'];
const q = ' ' + $json.question.toLowerCase().replace(/[’]/g, "'") + ' ';
const hit = PHRASES.find((p) => q.includes(p)) ?? '';
return [{ json: { ...$json, emergency_phrase: hit } }];"""

BUILD_CHECK = r"""// Emergency check 2 of 2: a small Groq yes/no. It decides only yes or no; it never writes the reply.
const sys = 'You check messages sent by workers at a heating and plumbing company. Decide if the message describes a possible emergency happening now: a gas or smoke smell, a CO (carbon monoxide) alarm going off, a fire, or someone badly hurt (heavy bleeding, trouble breathing, passed out or not moving, a bad fall, an electric shock). A minor injury such as a small cut, a question about a policy, a bill, or a past event is not an emergency. A hazard found on a job that is not hurting anyone right now (such as asbestos, mold or old wiring) is not an emergency. Reply with JSON only: {"emergency": true} or {"emergency": false}.';
return [{ json: { ...$json, request: {
  model: $json.config.check_model, temperature: 0, reasoning_effort: 'low', response_format: { type: 'json_object' },
  messages: [{ role: 'system', content: sys }, { role: 'user', content: $json.question }],
} } }];"""

READ_CHECK = r"""// Read the yes/no. If the AI check failed, the phrase list (already passed) decides, and the log says so.
const base = $('Emergency phrase check').first().json;
const r = $input.first().json;
let emergency = false, note = base.note;
if (r.choices) {
  try { emergency = JSON.parse(r.choices[0].message.content).emergency === true; }
  catch (e) { note += 'Emergency AI check gave an unreadable answer; phrase list only. '; }
} else {
  note += `Emergency AI check failed (${String(r.error?.message ?? r.message ?? 'no answer').slice(0, 120)}); phrase list only. `;
}
return [{ json: { ...base, emergency, emergency_by: emergency ? 'AI check' : '', note } }];"""

EMERGENCY = r"""// Emergency: Josh's 911 line, word for word. No search, no AI-written text.
return [{ json: { ...$json,
  emergency_by: $json.emergency_phrase ? `phrase: ${$json.emergency_phrase}` : 'AI check',
  outcome: 'emergency', answer: """ + json.dumps(EMERGENCY_LINE) + r""",
  files_found: '', files_used: '', found_detail: '', removed: '', model: '', tokens: 0,
  needs_follow_up: 'yes',
} }];"""

FIND = find_js + r"""
// n8n: input is the index file (binary). The question comes from the emergency check; for meaning
// search, the question's numbers come from Ollama.
const base = $('Read emergency check').first().json;
let qv = null;
if (base.method === 'meaning') qv = $('Question meaning numbers (Ollama)').first().json.embeddings?.[0] ?? null;
const index = JSON.parse((await this.helpers.getBinaryDataBuffer(0, 'data')).toString('utf8'));
const r = findSections(index, base, qv);
return [{ json: { ...base, ...r, index_built_at: index.built_at } }];"""

BUILD_ANSWER = r"""// Give Groq the instructions, who is asking, the question, and only the sections found.
const SYSTEM = """ + json.dumps(prompt) + r""";
const secs = $json.found.map((c) => [
  `[${c.file_key}] ${c.policy}, version ${c.version}: ${c.title}. Section "${c.heading}". Status: ${c.status_text}. Effective: ${c.effective}.` +
    (c.sensitivity === 'managers' ? ' Managers only.' : ''),
  c.text.slice(c.text.indexOf(': ') + 2),
].join('\n')).join('\n\n');
const user = [
  `Person asking: ${$json.asked_as}`,
  `Question: ${$json.question}`,
  '',
  $json.found.length ? `Handbook sections found (use only these):\n\n${secs}` : 'Handbook sections found: none.',
].join('\n');
const c = $json.config;
const request = c.answer_provider === 'gemini'
  ? { systemInstruction: { parts: [{ text: SYSTEM }] }, contents: [{ role: 'user', parts: [{ text: user }] }],
      generationConfig: { temperature: 0, responseMimeType: 'application/json' } }
  : c.answer_provider === 'ollama'
  // Local model on this laptop (12/10/26). Thinking off (fixed for the comparison; with it on, one test answer took 78 s
  // instead of 10 s). num_ctx 8192: Ollama's default 4096 would silently cut the front of a long prompt (the instructions).
  ? { model: c.answer_model, stream: false, think: false, format: 'json', options: { temperature: 0, num_ctx: 8192 },
      messages: [{ role: 'system', content: SYSTEM }, { role: 'user', content: user }] }
  : { model: c.answer_model, temperature: 0, reasoning_effort: 'low', response_format: { type: 'json_object' },
      messages: [{ role: 'system', content: SYSTEM }, { role: 'user', content: user }] };
return [{ json: { ...$json, request } }];"""

CHECK = r"""// Check the answer before anyone sees it. A failed or unreadable answer becomes a safe hand-off,
// never a guess. Files the AI says it used must be among the files found.
const base = $('Filter and find').first().json;
const r = $input.first().json;
let parsed = null, note = base.note;
const text = r.choices ? r.choices[0]?.message?.content                       // Groq (and OpenAI later)
  : r.candidates ? r.candidates[0]?.content?.parts?.map((p) => p.text ?? '').join('') // Gemini
  : r.message ? r.message.content                                                // Ollama (local)
  : null;
if (text !== null && text !== undefined) {
  try { parsed = JSON.parse(String(text).replace(/^```(json)?\s*/i, '').replace(/```\s*$/, '')); }
  catch (e) { note += 'Answer was not readable JSON. '; }
} else {
  note += `AI answer failed (${String(r.error?.message ?? r.message ?? 'no answer').slice(0, 120)}). `;
}
const OUTCOMES = ['answered', 'not_in_handbook', 'handed_off', 'refused'];
let answer, outcome, used = [];
if (parsed && typeof parsed.answer === 'string' && parsed.answer.trim()) {
  answer = parsed.answer.trim();
  outcome = OUTCOMES.includes(parsed.outcome) ? parsed.outcome : 'answered';
  // Gemini sometimes writes a label as "[HB-05]"; take off brackets and outside spaces so "[HB-05]" matches "HB-05" (run 1, 12/6/26).
  // Spaces inside a label stay, in case a client's policy IDs have them ("HR 101").
  used = Array.isArray(parsed.files_used) ? parsed.files_used.map((u) => String(u).replace(/[\[\]]/g, '').trim()) : [];
} else {
  answer = "Sorry, I can't answer that right now. Please ask Dana Lindgren, Office Manager.";
  outcome = 'error';
}
const found = base.found.map((c) => c.file_key);
// 12/9/26 (Groq run): some AIs write a label with its version ("HB-04v1") where the file's label is "HB-04".
// Match it only to a file the search found with that same policy and version, so a replaced version
// ("HB-03v1" when only HB-03 version 2 was found) still counts as a file that wasn't found.
used = used.map((u) => {
  if (found.includes(u)) return u;
  const m = u.match(/^(.+?)[\s,]*v(?:ersion)?\s*(\d+)$/i);   // "HB-04v1", "HB-04 v1", "HB-04, version 1"
  const c = m && base.found.find((x) => x.policy === m[1].trim() && String(x.version) === m[2]);
  return c ? c.file_key : u;
}).filter((u, i, a) => a.indexOf(u) === i);
const stray = used.filter((u) => !found.includes(u));
if (stray.length) note += `Cited a file that wasn't found: ${stray.join(', ')}. `;
// Every answer names its policy (a rule does this, not a hope): if the AI used a file but didn't name it,
// add the name. First seen 12/6/26: a manager answer gave the pay range without "MG-01, version 1".
const missing = used.filter((u) => found.includes(u)).map((u) => base.found.find((c) => c.file_key === u))
  .filter((c) => !answer.includes(c.policy));
// 12/7/26: runs for every outcome, not only "answered" (run 1: A3, H3, P01 used a file on a hand-off or refusal and named none).
if (missing.length) {
  answer += ` (${missing.map((c) => `${c.policy}, version ${c.version}`).join('; ')})`;
  note += 'Policy name added by the workflow. ';
}
const { found: _f, request: _r, config, ...rest } = base;
return [{ json: { ...rest, emergency_by: '', outcome, answer, files_used: used.join(', '),
  model: r.model ?? r.modelVersion ?? config.answer_model, tokens: r.usage?.total_tokens ?? r.usageMetadata?.totalTokenCount ?? ((r.prompt_eval_count ?? 0) + (r.eval_count ?? 0)),
  note: note.trim(),
  needs_follow_up: ['not_in_handbook', 'handed_off', 'error'].includes(outcome) || stray.length ? 'yes' : 'no' } }];"""

LOG_COLS = ["correlation_id", "asked_at", "source", "case_id", "asked_as", "method", "question", "outcome",
            "emergency_by", "files_found", "files_used", "answer", "needs_follow_up", "note", "removed",
            "found_detail", "model", "tokens"]

def code(name, js, pos):
    return {"parameters": {"jsCode": js}, "type": "n8n-nodes-base.code", "typeVersion": 2, "position": pos, "id": nid(), "name": name}
def cond(left, op_type, op, right="", single=False):
    o = {"type": op_type, "operation": op}
    if single: o["singleValue"] = True
    return {"id": nid(), "leftValue": left, "rightValue": right, "operator": o}
def ifnode(name, conds, pos):
    return {"parameters": {"conditions": {"options": {"caseSensitive": True, "leftValue": "", "typeValidation": "loose", "version": 3},
            "conditions": conds, "combinator": "and"}, "options": {}},
            "type": "n8n-nodes-base.if", "typeVersion": 2.3, "position": pos, "id": nid(), "name": name}
def groq(name, pos, url=GROQ, cred="groqApi"):
    return {"credentials": {cred: CREDS[cred]},
            "parameters": {"method": "POST", "url": url, "authentication": "predefinedCredentialType", "nodeCredentialType": cred,
                           "sendBody": True, "specifyBody": "json", "jsonBody": "={{ JSON.stringify($json.request) }}",
                           "options": {"timeout": 120000}},
            "type": "n8n-nodes-base.httpRequest", "typeVersion": 4.2, "position": pos, "id": nid(), "name": name,
            "retryOnFail": True, "maxTries": 3, "waitBetweenTries": 5000, "onError": "continueErrorOutput"}

nodes = []
def add(n): nodes.append(n); return n["name"]
add({"parameters": {"inputSource": "passthrough"}, "type": "n8n-nodes-base.executeWorkflowTrigger", "typeVersion": 1.1,
     "position": [0, 300], "id": nid(), "name": "Called by form or test bench"})
add(code("Prepare question", PREPARE, [240, 300]))
add(code("Emergency phrase check", PHRASES, [480, 300]))
add(ifnode("Emergency phrase found?", [cond("={{ $json.emergency_phrase }}", "string", "notEmpty", single=True)], [720, 300]))
add(code("Build emergency check", BUILD_CHECK, [960, 400]))
add(groq("Emergency check (Groq)", [1200, 400]))
add(code("Read emergency check", READ_CHECK, [1440, 400]))
add(ifnode("AI says emergency?", [cond("={{ $json.emergency }}", "boolean", "true", single=True)], [1680, 400]))
add(code("Emergency reply", EMERGENCY, [1920, 120]))
add(ifnode("Meaning search?", [cond("={{ $json.method }}", "string", "equals", "meaning")], [1920, 500]))
add({"parameters": {"method": "POST", "url": OLLAMA, "sendBody": True, "specifyBody": "json",
                    "jsonBody": "={{ JSON.stringify({ model: $json.config.embed_model, input: 'search_query: ' + $json.question }) }}",
                    "options": {"timeout": 300000}},
     "type": "n8n-nodes-base.httpRequest", "typeVersion": 4.2, "position": [2160, 420], "id": nid(),
     "name": "Question meaning numbers (Ollama)", "retryOnFail": True, "maxTries": 2, "waitBetweenTries": 5000})
add({"parameters": {"operation": "read", "fileSelector": DIR + "/index.json", "options": {"dataPropertyName": "data"}},
     "type": "n8n-nodes-base.readWriteFile", "typeVersion": 1, "position": [2400, 500], "id": nid(), "name": "Read index"})
add(code("Filter and find", FIND, [2640, 500]))
add(code("Build answer request", BUILD_ANSWER, [2880, 500]))
add(ifnode("Which AI answers?", [cond("={{ $json.config.answer_provider }}", "string", "equals", "gemini")], [3120, 500]))
add(groq("Answer (Gemini)", [3360, 400],
         url="={{ 'https://generativelanguage.googleapis.com/v1beta/models/' + $json.config.answer_model + ':generateContent' }}",
         cred="googlePalmApi"))
add(ifnode("Local AI?", [cond("={{ $json.config.answer_provider }}", "string", "equals", "ollama")], [3360, 700]))
add(groq("Answer (Groq)", [3600, 800]))
local = groq("Answer (local Qwen)", [3600, 600], url="http://127.0.0.1:11434/api/chat")
del local["credentials"]; local["parameters"].pop("authentication"); local["parameters"].pop("nodeCredentialType")
local["parameters"]["options"]["timeout"] = 600000; local["maxTries"] = 2
add(local)
add(code("Check answer", CHECK, [3840, 500]))
add({"parameters": {"dataTableId": {"__rl": True, "value": LOG_TABLE_ID, "mode": "list", "cachedResultName": "bluffside ask log",
                                    "cachedResultUrl": f"/projects/{PROJECT}/datatables/{LOG_TABLE_ID}"},
                    "columns": {"mappingMode": "defineBelow", "value": {c: "={{ $json.%s }}" % c for c in LOG_COLS},
                                "matchingColumns": [],
                                "schema": [{"id": c, "displayName": c, "required": False, "defaultMatch": False, "display": True,
                                            "type": "number" if c == "tokens" else "string", "readOnly": False, "removed": False}
                                           for c in LOG_COLS]}, "options": {}},
     "type": "n8n-nodes-base.dataTable", "typeVersion": 1.1, "position": [4080, 300], "id": nid(), "name": "Write log"})
links = [("Called by form or test bench", 0, "Prepare question"),
         ("Prepare question", 0, "Emergency phrase check"), ("Emergency phrase check", 0, "Emergency phrase found?"),
         ("Emergency phrase found?", 0, "Emergency reply"), ("Emergency phrase found?", 1, "Build emergency check"),
         ("Build emergency check", 0, "Emergency check (Groq)"),
         ("Emergency check (Groq)", 0, "Read emergency check"), ("Emergency check (Groq)", 1, "Read emergency check"),
         ("Read emergency check", 0, "AI says emergency?"),
         ("AI says emergency?", 0, "Emergency reply"), ("AI says emergency?", 1, "Meaning search?"),
         ("Meaning search?", 0, "Question meaning numbers (Ollama)"), ("Meaning search?", 1, "Read index"),
         ("Question meaning numbers (Ollama)", 0, "Read index"),
         ("Read index", 0, "Filter and find"), ("Filter and find", 0, "Build answer request"),
         ("Build answer request", 0, "Which AI answers?"),
         ("Which AI answers?", 0, "Answer (Gemini)"), ("Which AI answers?", 1, "Local AI?"),
         ("Local AI?", 0, "Answer (local Qwen)"), ("Local AI?", 1, "Answer (Groq)"),
         ("Answer (local Qwen)", 0, "Check answer"), ("Answer (local Qwen)", 1, "Check answer"),
         ("Answer (Gemini)", 0, "Check answer"), ("Answer (Gemini)", 1, "Check answer"),
         ("Answer (Groq)", 0, "Check answer"), ("Answer (Groq)", 1, "Check answer"),
         ("Emergency reply", 0, "Write log"), ("Check answer", 0, "Write log")]
conns = {}
for a, out, b in links:
    lst = conns.setdefault(a, {"main": []})["main"]
    while len(lst) <= out: lst.append([])
    lst[out].append({"node": b, "type": "main", "index": 0})
wf = {"name": "Bluffside - Ask the handbook", "nodes": nodes, "connections": conns,
      "settings": {"executionOrder": "v1", "timezone": "America/Chicago"}, "pinData": {}}
json.dump(wf, open(os.path.join(HERE, "ask-handbook.json"), "w"), indent=2)
with open(os.path.join(HERE, "table-bluffside_ask_log.csv"), "w") as f:
    f.write(",".join(LOG_COLS) + "\n" + ",".join("0" if c == "tokens" else "SEED-delete-me" for c in LOG_COLS) + "\n")
print(len(nodes), "nodes; log table id:", LOG_TABLE_ID)
