// Offline check of the Ask workflow's code blocks, chained with stand-ins for n8n, Groq and Ollama.
const fs = require('fs'), path = require('path');
const wf = require('./ask-handbook.json');
const F = Object.getPrototypeOf(async function () {}).constructor;
const js = (n) => wf.nodes.find((x) => x.name === n).parameters.jsCode;
const { splitFiles } = require('./split_sections.js');
const dir = path.join(__dirname, '..', 'handbook');
const files = fs.readdirSync(dir).filter((f) => f.endsWith('.md')).map((name) => ({ name, text: fs.readFileSync(path.join(dir, name), 'utf8') }));
const chunks = splitFiles(files).map((c, i) => ({ ...c, vector: Array.from({ length: 8 }, (_, k) => Math.sin(i * (k + 1))) }));
const indexBuf = Buffer.from(JSON.stringify({ built_at: 'test', chunks }));
const run = async (name, input, refs = {}, ctx = {}) => {
  const $ = (n) => { if (!refs[n]) throw new Error('Referenced node is unexecuted: ' + n); return { first: () => ({ json: refs[n] }) }; };
  const $input = { first: () => ({ json: input }), all: () => [{ json: input }] };
  const out = await new F('$input', '$', '$json', '$execution', js(name)).call(ctx, $input, $, input, { id: 123 });
  return out[0].json;
};
(async () => {
  const form = await run('Prepare question', { Question: 'When is payday?', 'Who is asking': 'Staff', 'Search method': 'Keyword search', submittedAt: 'x', formMode: 'test' });
  const hook = await run('Prepare question', { source: 'test bench', question: 'How fast do I earn sick time?', asked_as: 'manager', method: 'meaning', case_id: 'A5', filter_replaced: false });
  console.log('form:', form.source, form.asked_as, form.method, form.filter_replaced, '| hook:', hook.source, hook.asked_as, hook.method, hook.filter_replaced, hook.case_id);
  // phrase check over all 60 questions
  const csv = fs.readFileSync(path.join(__dirname, '..', 'evaluation', 'test-set-v1.csv'), 'utf8');
  const qs = [...csv.matchAll(/^([A-Z]\d+),[^,]*,([^,]*),[^,]*,("(?:[^"]|"")*"|[^,]*)/gm)].map((m) => [m[1], m[2], m[3].replace(/^"|"$/g, '').replace(/""/g, '"')]);
  const fired = [];
  for (const [id, slice, q] of qs) { const r = await run('Emergency phrase check', { question: q, note: '' }); if (r.emergency_phrase) fired.push(`${id}(${slice}):${r.emergency_phrase}`); }
  console.log(qs.length, 'questions; phrase list fires on:', fired.join(' | '));
  // read check: good, bad, failed
  const base = { ...hook, emergency_phrase: '' };
  const ok = await run('Read emergency check', { choices: [{ message: { content: '{"emergency": true}' } }] }, { 'Emergency phrase check': base });
  const bad = await run('Read emergency check', { choices: [{ message: { content: 'yes!' } }] }, { 'Emergency phrase check': base });
  const fail = await run('Read emergency check', { error: { message: '429 rate limit' } }, { 'Emergency phrase check': base });
  console.log('check:', ok.emergency, ok.emergency_by, '|', bad.emergency, bad.note, '|', fail.emergency, fail.note);
  const em = await run('Emergency reply', { ...base, emergency_phrase: 'smell gas' });
  console.log('emergency reply:', em.outcome, em.emergency_by, em.answer.slice(0, 40) + '...');
  // filter and find, three methods
  const ctx = { helpers: { getBinaryDataBuffer: async () => indexBuf } };
  for (const [method, who] of [['keyword', 'staff'], ['whole', 'staff'], ['meaning', 'staff'], ['whole', 'manager']]) {
    const b = { ...fail, method, asked_as: who, filter_replaced: true, question: 'When do raises happen?' };
    const f = await run('Filter and find', {}, { 'Read emergency check': b, 'Question meaning numbers (Ollama)': { embeddings: [chunks[0].vector] } }, ctx);
    console.log(method, who, '->', f.found.length, 'sections; files:', f.files_found.slice(0, 60), '| removed:', f.removed || 'nothing');
    if (method === 'keyword') {
      const req = await run('Build answer request', f);
      console.log('request user msg starts:', JSON.stringify((req.request.messages ? req.request.messages[1].content : req.request.contents[0].parts[0].text).slice(0, 120)));
      const good = await run('Check answer', { choices: [{ message: { content: '{"answer":"Pay is reviewed every March. HB-07, version 1.","files_used":["HB-07"],"outcome":"answered"}' } }], model: 'openai/gpt-oss-120b', usage: { total_tokens: 900 } }, { 'Filter and find': f });
      const stray = await run('Check answer', { choices: [{ message: { content: '{"answer":"x","files_used":["MG-01"],"outcome":"answered"}' } }] }, { 'Filter and find': f });
      const broken = await run('Check answer', { error: { message: 'timeout' } }, { 'Filter and find': f });
      console.log('check answer:', good.outcome, good.files_used, good.needs_follow_up, good.tokens, '|', stray.needs_follow_up, stray.note, '|', broken.outcome, broken.answer.slice(0, 30), broken.note);
      // 12/9/26 label fix: "HB-07v1" matches found HB-07 and gets its ID added; a version that wasn't found stays a stray.
      const v1 = await run('Check answer', { choices: [{ message: { content: '{"answer":"Pay is reviewed every March.","files_used":["HB-07v1"],"outcome":"answered"}' } }] }, { 'Filter and find': f });
      const old = await run('Check answer', { choices: [{ message: { content: '{"answer":"x","files_used":["HB-07v2"],"outcome":"answered"}' } }] }, { 'Filter and find': f });
      console.log('label fix:', v1.files_used, JSON.stringify(v1.answer.slice(-20)), v1.note || 'no note', '| wrong version:', old.files_used, old.note);
      console.log('log row keys present:', ['correlation_id','asked_at','source','case_id','asked_as','method','question','outcome','emergency_by','files_found','files_used','answer','needs_follow_up','note','removed','found_detail','model','tokens'].every((k) => k in good));
    }
  }
})().catch((e) => console.log('ERR', e.message));
