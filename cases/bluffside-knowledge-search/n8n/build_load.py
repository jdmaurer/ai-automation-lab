"""Builds "Bluffside - Load handbook" (Week 10, 2026-12-06).

Run it whenever the handbook changes. It reads the 12 handbook files, splits each into sections,
keeps each file's labels (policy, version, status, sensitivity) on every section, asks the local
search model (Ollama, nomic-embed-text) for each section's meaning numbers, and saves everything
to one file the Ask workflow reads: C:/Users/joshu/.n8n-files/bluffside/index.json.
Nothing leaves the laptop: Ollama runs at http://127.0.0.1:11434.
"""
import json, os, uuid
HERE = os.path.dirname(os.path.abspath(__file__))
DIR = "C:/Users/joshu/.n8n-files/bluffside"
OLLAMA = "http://127.0.0.1:11434/api/embed"   # 127.0.0.1, not localhost: n8n tries localhost the newer (IPv6) way first, and Ollama only answers the older (IPv4) way
EMBED_MODEL = "nomic-embed-text"
def nid(): return str(uuid.uuid4())

split_js = open(os.path.join(HERE, "split_sections.js")).read().split("if (typeof module")[0]
SPLIT = split_js + r"""
// n8n: each input item is one handbook file (binary "data").
const files = [];
for (let i = 0; i < $input.all().length; i++) {
  const item = $input.all()[i];
  const buf = await this.helpers.getBinaryDataBuffer(i, 'data');
  files.push({ name: item.binary.data.fileName, text: buf.toString('utf8') });
}
const chunks = splitFiles(files);
return chunks.map((c) => ({ json: c }));"""

BATCH = r"""// Send sections to Ollama 10 at a time (one call per batch instead of 69 calls).
// First run 12/6/26: one call per section took about 6 seconds each and one call timed out.
const sections = $input.all().map((i) => i.json);
const batches = [];
for (let i = 0; i < sections.length; i += 10) {
  batches.push({ json: { first: i, input: sections.slice(i, i + 10).map((s) => 'search_document: ' + s.text) } });
}
return batches;"""

ATTACH = r"""// Put each section's meaning numbers (from Ollama) next to its text and labels, then save one index file.
const sections = $('Split into sections').all().map((i) => i.json);
const vectors = $input.all().flatMap((i) => i.json.embeddings ?? []);
if (vectors.length !== sections.length) throw new Error(`Got ${vectors.length} sets of numbers from Ollama for ${sections.length} sections`);
const chunks = sections.map((s, i) => {
  const v = vectors[i];
  if (!Array.isArray(v) || !v.length) throw new Error(`No meaning numbers for ${s.chunk_id}`);
  return { ...s, vector: v };
});
const index = {
  built_at: new Date().toISOString(), embed_model: '""" + EMBED_MODEL + r"""',
  files: [...new Set(chunks.map((c) => c.file_key))].length, sections: chunks.length,
  dimensions: chunks[0].vector.length, chunks,
};
const bin = await this.helpers.prepareBinaryData(Buffer.from(JSON.stringify(index)), 'index.json', 'application/json');
return [{ json: { files: index.files, sections: index.sections, dimensions: index.dimensions,
  first_section: chunks[0].chunk_id, first_numbers: chunks[0].vector.slice(0, 5) }, binary: { data: bin } }];"""

nodes, links = [], []
def add(n, pos):
    n.update({"id": nid(), "position": pos}); nodes.append(n); return n["name"]
def link(a, b): links.append((a, b))

add({"parameters": {}, "type": "n8n-nodes-base.manualTrigger", "typeVersion": 1, "name": "Load handbook"}, [0, 300])
add({"parameters": {"operation": "read", "fileSelector": DIR + "/handbook/*.md", "options": {"dataPropertyName": "data"}},
     "type": "n8n-nodes-base.readWriteFile", "typeVersion": 1, "name": "Read handbook files"}, [220, 300])
add({"parameters": {"jsCode": SPLIT}, "type": "n8n-nodes-base.code", "typeVersion": 2, "name": "Split into sections"}, [440, 300])
add({"parameters": {"jsCode": BATCH}, "type": "n8n-nodes-base.code", "typeVersion": 2, "name": "Batches of 10"}, [660, 300])
add({"parameters": {"method": "POST", "url": OLLAMA, "sendBody": True, "specifyBody": "json",
                    "jsonBody": "={{ JSON.stringify({ model: '" + EMBED_MODEL + "', input: $json.input }) }}",
                    "options": {"timeout": 300000}},
     "type": "n8n-nodes-base.httpRequest", "typeVersion": 4.2, "name": "Meaning numbers (Ollama)",
     "retryOnFail": True, "maxTries": 2, "waitBetweenTries": 5000}, [880, 300])
add({"parameters": {"jsCode": ATTACH}, "type": "n8n-nodes-base.code", "typeVersion": 2, "name": "Build index"}, [1100, 300])
add({"parameters": {"operation": "write", "fileName": DIR + "/index.json", "dataPropertyName": "data", "options": {}},
     "type": "n8n-nodes-base.readWriteFile", "typeVersion": 1, "name": "Save index file"}, [1320, 300])
for a, b in [("Load handbook", "Read handbook files"), ("Read handbook files", "Split into sections"),
             ("Split into sections", "Batches of 10"), ("Batches of 10", "Meaning numbers (Ollama)"), ("Meaning numbers (Ollama)", "Build index"),
             ("Build index", "Save index file")]:
    link(a, b)
conns = {}
for a, b in links:
    conns.setdefault(a, {"main": [[]]})["main"][0].append({"node": b, "type": "main", "index": 0})
wf = {"name": "Bluffside - Load handbook", "nodes": nodes, "connections": conns,
      "settings": {"executionOrder": "v1", "timezone": "America/Chicago"}, "pinData": {}}
json.dump(wf, open(os.path.join(HERE, "load-handbook.json"), "w"), indent=2)
print(len(nodes), "nodes")
