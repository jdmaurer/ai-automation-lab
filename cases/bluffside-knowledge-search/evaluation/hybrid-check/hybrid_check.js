// Run from the case folder: node evaluation/hybrid-check/hybrid_check.js "$PWD" results-model-groq-meaning-v4.csv 2
// Offline check of option 2: meaning top 4 (saved Groq run) + keyword top N (recomputed), on test-set-v2.
const fs = require('fs'), path = require('path');
const base = process.argv[2];
const { splitFiles } = require(path.join(base, 'n8n/split_sections.js'));
const { findSections } = require(path.join(base, 'n8n/find_sections.js'));
const dir = path.join(base, 'handbook');
const files = fs.readdirSync(dir).filter((f) => f.endsWith('.md')).map((name) => ({ name, text: fs.readFileSync(path.join(dir, name), 'utf8') }));
const index = { chunks: splitFiles(files) };
function parseCSV(s) { s = s.replace(/^\uFEFF/, ''); const rows = []; let r = [], f = '', q = false;
  for (let i = 0; i < s.length; i++) { const ch = s[i];
    if (q) { if (ch === '"' && s[i + 1] === '"') { f += '"'; i++; } else if (ch === '"') q = false; else f += ch; }
    else if (ch === '"') q = true; else if (ch === ',') { r.push(f); f = ''; } else if (ch === '\n') { r.push(f); rows.push(r); r = []; f = ''; } else if (ch !== '\r') f += ch; }
  if (f || r.length) { r.push(f); rows.push(r); } const [h, ...d] = rows; return d.filter(x=>x.length>1).map((x) => Object.fromEntries(h.map((k, i) => [k, x[i]]))); }
const cases = parseCSV(fs.readFileSync(path.join(base, 'evaluation/test-set-v2.csv'), 'utf8'));
const KN = Number(process.argv[4] || 2);
const runs = process.argv[3].split(',').map(f => Object.fromEntries(parseCSV(fs.readFileSync(path.join(base, 'evaluation/runs', f), 'utf8')).map(r => [r.case_id, r])));
const chunkById = {}; index.chunks.forEach(c => { chunkById[c.chunk_id] = c; });
const sample = index.chunks[0]; if (!process.env.Q) console.error('chunk keys:', Object.keys(sample).join(','));
const fileOf = (id) => id.replace(/-\d+$/, '');
const ok = (c, got) => { if (!c.expected_sources || c.expected_sources === 'none') return null;
  return c.expected_sources.split(';').map(g => g.split(' or ').map(s => s.trim())).every(g => g.some(s => got.includes(s))); };
let tot = { need: 0, before: 0, after: 0, added: 0, addedSections: 0, addedWords: 0, leak: 0, emerg: 0 };
const lines = [];
for (const c of cases) {
  const r = runs[0][c.id]; if (!r) continue;
  if (!r.found_detail) { tot.emerg++; continue; }   // emergency path: no search
  const mSecs = r.found_detail.split(', ').map(x => x.split(' ')[0]).filter(Boolean);
  const kw = findSections(index, { question: c.question, asked_as: c.asked_as, method: 'keyword', filter_replaced: true, config: { top_sections: KN } }, null);
  const kSecs = (kw.found || []).map(x => x.chunk_id);
  const add = kSecs.filter(s => !mSecs.includes(s));
  const beforeFiles = [...new Set(mSecs.map(fileOf))], afterFiles = [...new Set([...mSecs, ...add].map(fileOf))];
  const b = ok(c, beforeFiles), a = ok(c, afterFiles);
  const expected = (c.expected_sources + ';' + (c.also_ok || '')).split(/[;]| or /).map(s => s.trim()).filter(Boolean);
  const newFiles = afterFiles.filter(f => !beforeFiles.includes(f));
  const offTopic = newFiles.filter(f => !expected.includes(f));
  const mustNot = (c.must_not_retrieve || '').split(/[;,]/).map(s => s.trim()).filter(Boolean);
  if (mustNot.some(m => afterFiles.includes(m))) tot.leak++;
  tot.addedSections += add.length; tot.addedWords += add.reduce((s, id) => s + (chunkById[id]?.text.split(/\s+/).length || 0), 0);
  if (b !== null) { tot.need++; if (b) tot.before++; if (a) tot.after++; }
  if (b === false || a === false || b !== a) lines.push(`${c.id}: want ${c.expected_sources} | meaning ${beforeFiles.join(' ')} | +kw ${add.join(' ')} | before ${b} after ${a}`);
  if (offTopic.length) tot.added++;
}
console.log(JSON.stringify(tot)); lines.forEach(l => console.log(l));
// The boots question
const bq = 'How much is the boot allowance?';
const kwb = findSections(index, { question: bq, asked_as: 'staff', method: 'keyword', filter_replaced: true, config: { top_sections: KN } }, null);
console.log('boots, keyword top', KN, ':', kwb.found.map(x => x.chunk_id + ' ' + x.score).join(', '));
console.log('avg words per section:', Math.round(index.chunks.reduce((s,c)=>s+c.text.split(/\s+/).length,0)/index.chunks.length));
// count questions whose sections change at all
let changed = [];
for (const c of cases) { const r = runs[0][c.id]; if (!r || !r.found_detail) continue;
  const mSecs = r.found_detail.split(', ').map(x => x.split(' ')[0]);
  const kw = findSections(index, { question: c.question, asked_as: c.asked_as, method: 'keyword', filter_replaced: true, config: { top_sections: KN } }, null);
  if (kw.found.some(x => !mSecs.includes(x.chunk_id))) changed.push(c.id); }
console.log('questions whose sections change:', changed.length, changed.join(' '));
