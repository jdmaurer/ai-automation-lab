"""Builds "Bluffside - Question form" (Week 10, 2026-12-06): the door people use.
Form -> "Bluffside - Ask the handbook" (does all the work) -> shows the answer.
The test bench is a second door to the same workflow, so what is tested is what people use.
"""
import json, os, uuid
HERE = os.path.dirname(os.path.abspath(__file__))
CORE_ID = os.environ.get("CORE_ID", "8cIG4BHxd41pnPEf")   # "Bluffside - Ask the handbook", imported by Josh 12/6/26
def nid(): return str(uuid.uuid4())
nodes = [
    {"parameters": {"formTitle": "Bluffside Handbook Helper (lab)",
                    "formDescription": "Synthetic lab data. Ask a question about Bluffside's staff handbook.",
                    "formFields": {"values": [
                        {"fieldLabel": "Question", "fieldType": "textarea", "requiredField": True},
                        {"fieldLabel": "Who is asking", "fieldType": "dropdown", "requiredField": True,
                         "fieldOptions": {"values": [{"option": "Staff"}, {"option": "Manager"}]}},
                        {"fieldLabel": "Search method", "fieldType": "dropdown", "requiredField": True,
                         "fieldOptions": {"values": [{"option": "Meaning search"}, {"option": "Keyword search"},
                                                     {"option": "Whole handbook"}]}}]},
                    "options": {}},
     "type": "n8n-nodes-base.formTrigger", "typeVersion": 2.2, "position": [0, 300], "id": nid(),
     "name": "Question form", "webhookId": "5b3c2f1e-8d4a-4c6b-9e21-b1a5f1d3a5c0"},
    {"parameters": {"workflowId": {"__rl": True, "value": CORE_ID, "mode": "id"},
                    "workflowInputs": {"mappingMode": "defineBelow", "value": {}, "matchingColumns": [], "schema": [],
                                       "attemptToConvertTypes": False, "convertFieldsToString": True},
                    "options": {"waitForSubWorkflow": True}},
     "type": "n8n-nodes-base.executeWorkflow", "typeVersion": 1.2, "position": [240, 300], "id": nid(),
     "name": "Ask the handbook"},
    {"parameters": {"operation": "completion", "respondWith": "text", "completionTitle": "Bluffside Handbook Helper",
                    "completionMessage": "={{ $json.answer }}", "options": {}},
     "type": "n8n-nodes-base.form", "typeVersion": 1, "position": [480, 300], "id": nid(), "name": "Show answer"},
]
conns = {"Question form": {"main": [[{"node": "Ask the handbook", "type": "main", "index": 0}]]},
         "Ask the handbook": {"main": [[{"node": "Show answer", "type": "main", "index": 0}]]}}
wf = {"name": "Bluffside - Question form", "nodes": nodes, "connections": conns,
      "settings": {"executionOrder": "v1", "timezone": "America/Chicago"}, "pinData": {}}
json.dump(wf, open(os.path.join(HERE, "question-form.json"), "w"), indent=2)
print(len(nodes), "nodes; calls workflow", CORE_ID)
