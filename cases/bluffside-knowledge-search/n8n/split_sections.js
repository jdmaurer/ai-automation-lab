// Split each handbook file into sections, and keep the file's labels (policy, version, status, sensitivity) on every section.
// Labels let plain rules remove files before any search: replaced versions, and managers-only files when staff ask.
// Shared by the n8n "Split into sections" block (pasted in by build_load.py) and the offline check below.
function splitFiles(files) {   // files: [{ name, text }]
  const parsed = files.map(({ name, text }) => {
    const lines = text.replace(/\r/g, '').split('\n');
    const cell = (label) => {
      const row = lines.find((l) => l.startsWith(`| ${label} |`));
      return row ? row.split('|')[2].trim() : '';
    };
    const title = (lines.find((l) => l.startsWith('# ')) || '# ').slice(2).replace(/^Bluffside Heating & Plumbing — /, '').trim();
    const sections = [];
    let heading = 'Intro', body = [];
    const flush = () => {
      const t = body.join('\n').trim();
      if (t) sections.push({ heading, body: t });
    };
    // Skip the title and the label table at the top; keep tables in the body (vacation amounts, pay ranges).
    // First version skipped every table line, so HB-01's vacation table and MG-01's pay ranges were lost
    // (found by the lock smoke check, 12/6/26).
    let phase = 'title';
    for (const l of lines) {
      if (phase === 'title') { if (l.startsWith('|')) phase = 'labels'; continue; }
      if (phase === 'labels') { if (l.startsWith('|')) continue; phase = 'body'; }
      if (/^\|[\s|:-]+\|$/.test(l.trim())) continue;   // table divider line
      if (l.startsWith('# ')) continue;
      if (/^Synthetic example for a fictitious company/.test(l)) continue;
      if (l.startsWith('## ')) { flush(); heading = l.slice(3).trim(); body = []; continue; }
      body.push(l);
    }
    flush();
    return { name, title, policy: cell('Policy ID'), version: cell('Version'), owner: cell('Owner'),
             status: /^REPLACED/i.test(cell('Status')) ? 'replaced' : 'current',
             status_text: cell('Status'), effective: cell('Effective date'),
             sensitivity: /managers only/i.test(cell('Sensitivity')) ? 'managers' : 'staff', sections };
  });
  const count = {};
  parsed.forEach((f) => { count[f.policy] = (count[f.policy] || 0) + 1; });
  const chunks = [];
  for (const f of parsed) {
    const file_key = count[f.policy] > 1 ? `${f.policy}v${f.version}` : f.policy;   // HB-03v1, HB-03v2, HB-01 ...
    f.sections.forEach((s, i) => chunks.push({
      chunk_id: `${file_key}-${i + 1}`, file_key, file_name: f.name, policy: f.policy, version: f.version,
      title: f.title, heading: s.heading, status: f.status, status_text: f.status_text, effective: f.effective,
      sensitivity: f.sensitivity, owner: f.owner,
      text: `${f.title} (${f.policy}, version ${f.version}). ${s.heading}: ${s.body}`,
    }));
  }
  return chunks;
}
if (typeof module !== 'undefined') module.exports = { splitFiles };
