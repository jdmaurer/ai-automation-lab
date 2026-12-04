"""Builds "Kettle Creek - Alerts" (Week 9 Block B item 2, 2026-12-04).

Two ways in, one way out (an email to the alerts Gmail):
1. Crash alarm: an Error Trigger. Paperwork Intake names this workflow as its Error Workflow,
   so any run that crashes (published runs only) sends an email right away.
2. Daily check: weekdays at 5 PM Central, read the file log and email if today had
   no files at all, any "AI reading failed" files, or any files held by the daily limit.
   Most problems in Paperwork Intake are logged as exceptions, not crashes, so this
   check catches more than the crash alarm.
"""
import json, os, uuid
def nid(): return str(uuid.uuid4())

ALERT_TO = "jdmaurerlabsalerts@gmail.com"   # who gets the alert; for a client, the person who looks after the workflow
SMTP = {"id": "oIqbR0ED5HuGWnL9", "name": "Gmail SMTP - alerts"}
FILE_LOG = {"__rl": True, "value": "ny5ujCJJdSmwAdwA", "mode": "list", "cachedResultName": "kc file log",
            "cachedResultUrl": "/projects/tROV5LmWfFMPE6X7/datatables/ny5ujCJJdSmwAdwA"}

CRASH = r"""// Paperwork Intake crashed. Say which run, where it stopped and the error, so the
// failure can be looked up in the Executions list without rerunning anything.
const e = $json.execution ?? {};
const w = $json.workflow ?? {};
const when = DateTime.now().setZone('America/Chicago').toFormat('ccc LLL d, h:mm a');
const text = [
  `The paperwork workflow stopped with an error (${when} Central).`,
  '',
  `Workflow: ${w.name ?? 'unknown'}`,
  `Run: ${e.id ?? 'unknown'} (tracking ID kc-${e.id ?? '?'})`,
  `Stopped at: ${e.lastNodeExecuted ?? 'unknown'}`,
  `Error: ${(e.error?.message ?? 'no message').toString().slice(0, 300)}`,
  e.url ? `Open the run: ${e.url}` : '',
  '',
  'The file in that run may have no line in the file log. Check the run, then ask the sender to resend it.',
].filter((l) => l !== null).join('\n');
return [{ json: { subject: 'Kettle Creek paperwork: the workflow crashed', text } }];"""

DAILY = r"""// Daily check (weekdays, 5 PM Central). Reads today's rows in the file log.
// No email when today looks normal; returning nothing stops the workflow here.
const TZ = 'America/Chicago';
const today = DateTime.now().setZone(TZ).toISODate();
const rows = $input.all().map((i) => i.json)
  .filter((r) => r.id !== undefined && DateTime.fromISO(r.received_at).setZone(TZ).toISODate() === today);
const failed = rows.filter((r) => /^AI reading failed/.test(r.reason ?? ''));
const held = rows.filter((r) => /^Daily reading limit/.test(r.reason ?? ''));
const list = (rs) => rs.map((r) => `  - ${r.file_name} (${r.correlation_id}): ${(r.reason ?? '').slice(0, 160)}`).join('\n');
const parts = [];
if (!rows.length) parts.push('No files came in today. If paperwork was sent, check that n8n is running and the form opens.');
if (failed.length) parts.push(`${failed.length} file(s) could not be read by the AI service. They are in the exception list; resend them once the service is back:\n${list(failed)}`);
if (held.length) parts.push(`${held.length} file(s) were held by the daily reading limit, with no AI used. Find out why the limit was reached, then resend them:\n${list(held)}`);
if (!parts.length) return [];
const text = [`Daily check for ${today}: ${rows.length} file(s) logged today.`, ...parts].join('\n\n');
const subject = !rows.length ? 'Kettle Creek paperwork: no files today' : 'Kettle Creek paperwork: files need attention';
return [{ json: { subject, text } }];"""

def code(name, js, pos):
    return {"parameters": {"jsCode": js}, "type": "n8n-nodes-base.code", "typeVersion": 2,
            "position": pos, "id": nid(), "name": name}

def email(name, pos):
    return {"parameters": {"fromEmail": f"jdmaurer Labs Alerts <{ALERT_TO}>", "toEmail": ALERT_TO,
                           "subject": "={{ $json.subject }}", "emailFormat": "text", "text": "={{ $json.text }}",
                           "options": {"appendAttribution": False}},
            "type": "n8n-nodes-base.emailSend", "typeVersion": 2.1, "position": pos, "id": nid(), "name": name,
            "credentials": {"smtp": SMTP}, "webhookId": nid()}

nodes = [
    {"parameters": {}, "type": "n8n-nodes-base.errorTrigger", "typeVersion": 1, "position": [0, 0], "id": nid(),
     "name": "Paperwork workflow crashed"},
    code("Write crash alert", CRASH, [240, 0]),
    email("Email crash alert", [480, 0]),
    {"parameters": {"rule": {"interval": [{"field": "cronExpression", "expression": "0 17 * * 1-5"}]}},
     "type": "n8n-nodes-base.scheduleTrigger", "typeVersion": 1.2, "position": [0, 240], "id": nid(),
     "name": "Weekdays at 5 PM"},
    {"parameters": {"operation": "get", "dataTableId": FILE_LOG, "returnAll": True},
     "type": "n8n-nodes-base.dataTable", "typeVersion": 1.1, "position": [240, 240], "id": nid(),
     "name": "Get file log", "alwaysOutputData": True},
    code("Check today", DAILY, [480, 240]),
    email("Email daily alert", [720, 240]),
]
links = [("Paperwork workflow crashed", "Write crash alert"), ("Write crash alert", "Email crash alert"),
         ("Weekdays at 5 PM", "Get file log"), ("Get file log", "Check today"), ("Check today", "Email daily alert")]
conns = {}
for a, b in links:
    conns.setdefault(a, {"main": [[]]})["main"][0].append({"node": b, "type": "main", "index": 0})

wf = {"name": "Kettle Creek - Alerts", "nodes": nodes, "connections": conns,
      "settings": {"executionOrder": "v1", "timezone": "America/Chicago"}, "pinData": {}}
json.dump(wf, open(os.path.join(os.getcwd(), "alerts.json"), "w"), indent=2)
print(len(nodes), "nodes")
