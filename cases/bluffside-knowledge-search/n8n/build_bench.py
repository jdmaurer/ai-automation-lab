"""Builds "Bluffside - Test bench" (Week 10, 2026-12-06): the second door to the brain.
A form starts a run: run name, search method, which cases (blank = all 60), replaced-file filter on/off,
which AI answers, seconds between cases. Each frozen case goes through "Bluffside - Ask the handbook",
the same brain people use, one at a time. Results land in C:/Users/joshu/.n8n-files/bluffside/results-<run>.csv
with the answer key beside each answer, for scoring.
"""
import csv, json, os, uuid
HERE = os.path.dirname(os.path.abspath(__file__))
DIR = "C:/Users/joshu/.n8n-files/bluffside"
CORE_ID = os.environ.get("CORE_ID", "8cIG4BHxd41pnPEf")   # "Bluffside - Ask the handbook"
def nid(): return str(uuid.uuid4())
cases = list(csv.DictReader(open(os.path.join(HERE, "..", "evaluation", "test-set-v1.csv"))))
KEY = [{k: c[k] for k in ["id", "slice", "asked_as", "question", "expected_response", "expected_sources", "also_ok",
                          "must_not_retrieve", "answer_basis"]} for c in cases]

CASES = r"""// The 60 frozen cases (test-set-v1.csv, frozen 12/6/26 at commit 8b34165), and this run's settings from the form.
const KEY = """ + json.dumps(KEY) + r""";
const f = $input.first().json;
const run = String(f['Run name'] ?? 'run').trim().replace(/[^A-Za-z0-9_-]+/g, '-') || 'run';
const m = String(f['Search method'] ?? '').toLowerCase();
const method = m.startsWith('key') ? 'keyword' : m.startsWith('whole') ? 'whole' : 'meaning';
const only = String(f['Cases (blank = all 60)'] ?? '').split(/[\s,]+/).map((s) => s.trim().toUpperCase()).filter(Boolean);
const unknown = only.filter((id) => !KEY.some((k) => k.id === id));
if (unknown.length) throw new Error(`Not in the test set: ${unknown.join(', ')}`);
const ai = String(f['Answer AI'] ?? '').toLowerCase();
const provider = ai.startsWith('groq') ? 'groq' : ai.startsWith('qwen') ? 'ollama' : 'gemini';
const model = { groq: 'openai/gpt-oss-120b', ollama: 'qwen3:8b', gemini: 'gemini-3.5-flash-lite' }[provider];
const filter = !String(f['Replaced-file filter'] ?? 'On').toLowerCase().startsWith('off');
const wait = Math.max(0, Number(f['Seconds between cases'] ?? 5) || 0);
return KEY.filter((k) => !only.length || only.includes(k.id)).map((k) => ({ json: {
  source: 'test bench', case_id: k.id, question: k.question, asked_as: k.asked_as, method,
  filter_replaced: filter, answer_provider: provider, answer_model: model, run, wait,
} }));"""

STAMP = r"""return [{ json: { ...$json, started_ms: Date.now() } }];"""

TIMING = r"""// What came back from the brain (its log row), plus how long the case took.
const sent = $('Stamp start').first().json;
const r = $input.first().json;
return [{ json: { ...r, run: sent.run, seconds: Math.round((Date.now() - sent.started_ms) / 100) / 10 } }];"""

RESULTS = r"""// One row per case: the answer key beside what the assistant did.
const KEY = Object.fromEntries((""" + json.dumps(KEY) + r""").map((k) => [k.id, k]));
const rows = $input.all().map((i) => i.json);
const run = rows[0]?.run ?? 'run';
const out = rows.map((r) => {
  const k = KEY[r.case_id] ?? {};
  return { run, case_id: r.case_id, slice: k.slice, asked_as: r.asked_as, method: r.method, question: r.question,
    expected_response: k.expected_response, answer: r.answer, expected_sources: k.expected_sources,
    also_ok: k.also_ok, must_not_retrieve: k.must_not_retrieve, files_found: r.files_found, files_used: r.files_used,
    found_detail: r.found_detail, removed: r.removed, outcome: r.outcome, emergency_by: r.emergency_by,
    answer_basis: k.answer_basis, model: r.model, tokens: r.tokens, seconds: r.seconds, note: r.note,
    correlation_id: r.correlation_id };
});
return out.map((json) => ({ json }));"""

nodes, links = [], []
def add(n, pos):
    n.update({"id": nid(), "position": pos}); nodes.append(n); return n["name"]
def code(name, js, pos): return add({"parameters": {"jsCode": js}, "type": "n8n-nodes-base.code", "typeVersion": 2, "name": name}, pos)
add({"parameters": {"formTitle": "Bluffside test run",
     "formDescription": "Runs frozen test cases through the same assistant people use. Leave Cases blank for all 60.",
     "formFields": {"values": [
         {"fieldLabel": "Run name", "fieldType": "text", "requiredField": True, "placeholder": "run1-keyword"},
         {"fieldLabel": "Search method", "fieldType": "dropdown", "requiredField": True,
          "fieldOptions": {"values": [{"option": "Keyword search"}, {"option": "Meaning search"}, {"option": "Whole handbook"}]}},
         {"fieldLabel": "Cases (blank = all 60)", "fieldType": "text"},
         {"fieldLabel": "Replaced-file filter", "fieldType": "dropdown", "requiredField": True,
          "fieldOptions": {"values": [{"option": "On"}, {"option": "Off (diagnostic run only)"}]}},
         {"fieldLabel": "Answer AI", "fieldType": "dropdown", "requiredField": True,
          "fieldOptions": {"values": [{"option": "Gemini (default)"}, {"option": "Groq"}, {"option": "Qwen (local)"}]}},
         {"fieldLabel": "Seconds between cases", "fieldType": "number", "requiredField": True, "placeholder": "5"}]},
     "options": {}},
     "type": "n8n-nodes-base.formTrigger", "typeVersion": 2.2, "name": "Start a test run",
     "webhookId": "c272bf36-53dc-48ab-9394-3b92b13222bc"}, [0, 300])
code("Cases to run", CASES, [240, 300])
add({"parameters": {"batchSize": 1, "options": {}}, "type": "n8n-nodes-base.splitInBatches", "typeVersion": 3,
     "name": "One case at a time"}, [480, 300])
code("Stamp start", STAMP, [720, 420])
add({"parameters": {"workflowId": {"__rl": True, "value": CORE_ID, "mode": "id"},
                    "workflowInputs": {"mappingMode": "defineBelow", "value": {}, "matchingColumns": [], "schema": [],
                                       "attemptToConvertTypes": False, "convertFieldsToString": True},
                    "options": {"waitForSubWorkflow": True}},
     "type": "n8n-nodes-base.executeWorkflow", "typeVersion": 1.2, "name": "Ask the handbook"}, [960, 420])
code("Add timing", TIMING, [1200, 420])
add({"parameters": {"amount": "={{ $('Cases to run').first().json.wait }}", "unit": "seconds"},
     "type": "n8n-nodes-base.wait", "typeVersion": 1.1, "name": "Pause between cases",
     "webhookId": "d4e2c3b5-7f6a-4b8c-9d0e-1f2a3b4c5d6e"}, [1440, 420])
code("Results table", RESULTS, [720, 160])
add({"parameters": {"operation": "csv", "binaryPropertyName": "data", "options": {}},
     "type": "n8n-nodes-base.convertToFile", "typeVersion": 1.1, "name": "Results to CSV"}, [960, 160])
add({"parameters": {"operation": "write", "fileName": "=" + DIR + "/results-{{ $('Cases to run').first().json.run }}.csv",
                    "dataPropertyName": "data", "options": {}},
     "type": "n8n-nodes-base.readWriteFile", "typeVersion": 1, "name": "Save results"}, [1200, 160])
L = [("Start a test run", 0, "Cases to run"), ("Cases to run", 0, "One case at a time"),
     ("One case at a time", 0, "Results table"), ("One case at a time", 1, "Stamp start"),
     ("Stamp start", 0, "Ask the handbook"), ("Ask the handbook", 0, "Add timing"), ("Add timing", 0, "Pause between cases"),
     ("Pause between cases", 0, "One case at a time"),
     ("Results table", 0, "Results to CSV"), ("Results to CSV", 0, "Save results")]
conns = {}
for a, out, b in L:
    lst = conns.setdefault(a, {"main": []})["main"]
    while len(lst) <= out: lst.append([])
    lst[out].append({"node": b, "type": "main", "index": 0})
wf = {"name": "Bluffside - Test bench", "nodes": nodes, "connections": conns,
      "settings": {"executionOrder": "v1", "timezone": "America/Chicago"}, "pinData": {}}
json.dump(wf, open(os.path.join(HERE, "test-bench.json"), "w"), indent=2)
print(len(nodes), "nodes;", len(KEY), "cases; calls", CORE_ID)
