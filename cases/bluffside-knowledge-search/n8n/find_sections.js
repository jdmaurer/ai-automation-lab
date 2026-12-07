// Filters, then finds sections, for the Ask workflow. Shared by the n8n "Filter and find" block
// (pasted in by build_ask.py) and the offline check (check_find.js).
const STOP = new Set(('a an and are as at be but by can do does for from get go got have how i if in is it its ' +
  'me my no not of on or our so than that the their them then there they this to up us was we what when where ' +
  'which who will with would you your yours am im ive dont cant u').split(' '));
function words(text) {
  return String(text).toLowerCase().replace(/[’']/g, '').split(/[^a-z0-9$.]+/)
    .map((w) => w.replace(/^\.+|\.+$/g, ''))
    .filter((w) => w && !STOP.has(w))
    .map((w) => (w.length > 3 && w.endsWith('s') && !w.endsWith('ss') ? w.slice(0, -1) : w));
}
// Rules only: remove replaced files (unless the filter is off for the diagnostic run) and
// managers-only files when staff ask. The AI never sees what is removed here.
function filterChunks(chunks, askedAs, filterReplaced) {
  const removed = new Set();
  const allowed = chunks.filter((c) => {
    if (filterReplaced && c.status === 'replaced') { removed.add(`${c.file_key} (replaced)`); return false; }
    if (askedAs !== 'manager' && c.sensitivity === 'managers') { removed.add(`${c.file_key} (managers only)`); return false; }
    return true;
  });
  return { allowed, removed: [...removed] };
}
// Keyword search: BM25 scoring over the allowed sections. Sections with no shared words are not returned.
function keywordSearch(chunks, question, k) {
  const q = [...new Set(words(question))];
  const docs = chunks.map((c) => words(c.text));
  const avg = docs.reduce((s, d) => s + d.length, 0) / Math.max(docs.length, 1);
  const df = {};
  docs.forEach((d) => new Set(d).forEach((w) => { df[w] = (df[w] || 0) + 1; }));
  const N = docs.length;
  const scored = chunks.map((c, i) => {
    const tf = {};
    docs[i].forEach((w) => { tf[w] = (tf[w] || 0) + 1; });
    let score = 0;
    for (const w of q) {
      if (!tf[w]) continue;
      const idf = Math.log(1 + (N - df[w] + 0.5) / (df[w] + 0.5));
      score += idf * (tf[w] * 2.2) / (tf[w] + 1.2 * (0.25 + 0.75 * docs[i].length / avg));
    }
    return { ...c, score: Math.round(score * 1000) / 1000 };
  });
  return scored.filter((c) => c.score > 0).sort((a, b) => b.score - a.score).slice(0, k);
}
// Meaning search: closeness (cosine) between the question's numbers and each section's numbers.
function meaningSearch(chunks, qv, k) {
  const norm = (v) => Math.sqrt(v.reduce((s, x) => s + x * x, 0));
  const qn = norm(qv);
  return chunks.map((c) => {
    let dot = 0;
    for (let i = 0; i < qv.length; i++) dot += qv[i] * c.vector[i];
    return { ...c, score: Math.round((dot / (qn * norm(c.vector))) * 1000) / 1000 };
  }).sort((a, b) => b.score - a.score).slice(0, k);
}
function findSections(index, base, qv) {
  const { allowed, removed } = filterChunks(index.chunks, base.asked_as, base.filter_replaced);
  let found;
  if (base.method === 'whole') found = allowed.map((c) => ({ ...c, score: null }));
  else if (base.method === 'keyword') found = keywordSearch(allowed, base.question, base.config.top_sections);
  else {
    if (!Array.isArray(qv) || !qv.length) throw new Error('No meaning numbers came back for the question');
    found = meaningSearch(allowed, qv, base.config.top_sections);
  }
  found = found.map(({ vector, ...rest }) => rest);   // drop the numbers: the AI only needs the words
  const files = [...new Set(found.map((c) => c.file_key))];
  return { allowed_sections: allowed.length, removed: removed.join(', '), found, files_found: files.join(', '),
           found_detail: found.map((c) => `${c.chunk_id}${c.score === null ? '' : ' ' + c.score}`).join(', ') };
}
if (typeof module !== 'undefined') module.exports = { words, filterChunks, keywordSearch, meaningSearch, findSections };
