// Offline check of the rules-only parts (no Ollama here): filters and keyword search on the real handbook,
// against the test set's expected files. Meaning search needs Ollama and is checked in n8n.
const fs = require('fs'), path = require('path');
const { splitFiles } = require('./split_sections.js');
const { findSections } = require('./find_sections.js');
const dir = path.join(__dirname, '..', 'handbook');
const files = fs.readdirSync(dir).filter((f) => f.endsWith('.md')).map((name) => ({ name, text: fs.readFileSync(path.join(dir, name), 'utf8') }));
const index = { chunks: splitFiles(files) };
const csv = fs.readFileSync(path.join(__dirname, '..', 'evaluation', 'test-set-v1.csv'), 'utf8');
function parseCSV(s) { const rows = []; let r = [], f = '', q = false;
  for (let i = 0; i < s.length; i++) { const ch = s[i];
    if (q) { if (ch === '"' && s[i + 1] === '"') { f += '"'; i++; } else if (ch === '"') q = false; else f += ch; }
    else if (ch === '"') q = true; else if (ch === ',') { r.push(f); f = ''; } else if (ch === '\n') { r.push(f); rows.push(r); r = []; f = ''; } else if (ch !== '\r') f += ch; }
  if (f || r.length) { r.push(f); rows.push(r); } const [h, ...d] = rows; return d.map((x) => Object.fromEntries(h.map((k, i) => [k, x[i]]))); }
const cases = parseCSV(csv);
let hit = 0, need = 0, leak = 0;
for (const c of cases) {
  const base = { question: c.question, asked_as: c.asked_as, method: 'keyword', filter_replaced: true, config: { top_sections: 4 } };
  const r = findSections(index, base, null);
  const got = r.files_found.split(', ').filter(Boolean);
  const mustNot = (c.must_not_retrieve || '').split(/[;,]/).map((s) => s.trim()).filter(Boolean);
  if (mustNot.some((m) => got.includes(m))) { leak++; console.log('MUST-NOT FOUND', c.id, got); }
  if (c.expected_sources === 'none') continue;
  need++;
  const groups = c.expected_sources.split(';').map((g) => g.split(' or ').map((s) => s.trim()));
  const ok = groups.every((g) => g.some((s) => got.includes(s)));
  if (ok) hit++; else console.log('miss', c.id, 'want', c.expected_sources, 'got', got.join(' '));
}
const whole = findSections(index, { question: 'x', asked_as: 'staff', method: 'whole', filter_replaced: true, config: { top_sections: 4 } }, null);
const wholeM = findSections(index, { question: 'x', asked_as: 'manager', method: 'whole', filter_replaced: false, config: { top_sections: 4 } }, null);
console.log(`keyword search: right file(s) found in the top 4 for ${hit} of ${need} cases; must-not files found: ${leak}`);
console.log('whole handbook, staff:', whole.allowed_sections, 'sections; removed:', whole.removed);
console.log('whole handbook, manager, filter off:', wholeM.allowed_sections, 'sections; removed:', wholeM.removed || 'nothing');
console.log('staff whole-handbook words:', whole.found.reduce((s, c) => s + c.text.split(/\s+/).length, 0));
