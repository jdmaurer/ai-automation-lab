// Every Code block in every workflow file must at least parse (the 12/6/26 run 1 stopped on an apostrophe).
const fs = require('fs');
const F = Object.getPrototypeOf(async function () {}).constructor;
let bad = 0, n = 0;
for (const f of fs.readdirSync(__dirname).filter((x) => x.endsWith('.json'))) {
  const wf = JSON.parse(fs.readFileSync(__dirname + '/' + f, 'utf8'));
  for (const node of wf.nodes || []) {
    if (node.type !== 'n8n-nodes-base.code') continue;
    n++;
    try { new F('$input', '$', '$json', '$execution', node.parameters.jsCode); }
    catch (e) { bad++; console.log('SYNTAX', f, node.name, e.message); }
  }
}
console.log(`${n} code blocks checked, ${bad} with syntax errors`);
