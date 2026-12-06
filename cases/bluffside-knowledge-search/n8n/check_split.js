const fs = require('fs'), path = require('path');
const { splitFiles } = require('./split_sections.js');
const dir = path.join(__dirname, '..', 'handbook');
const files = fs.readdirSync(dir).filter((f) => f.endsWith('.md')).map((name) => ({ name, text: fs.readFileSync(path.join(dir, name), 'utf8') }));
const chunks = splitFiles(files);
const by = {};
chunks.forEach((c) => { (by[c.file_key] = by[c.file_key] || []).push(c.heading); });
console.log(files.length, 'files,', chunks.length, 'sections');
for (const [k, v] of Object.entries(by)) { const c = chunks.find((x) => x.file_key === k); console.log(k, c.status, c.sensitivity, '|', v.join(' / ')); }
console.log('longest section words:', Math.max(...chunks.map((c) => c.text.split(/\s+/).length)));
