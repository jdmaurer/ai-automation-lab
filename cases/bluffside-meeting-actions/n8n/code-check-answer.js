// Decide whether the AI's answer can be trusted as a COMPLETE list.
// A cut-off or unreadable answer writes nothing: a short list that looks finished is worse than no list.
const r = $input.first().json;
// Two reply shapes: Groq (choices) and Gemini (candidates). Read both into the same three things.
const g = r.candidates?.[0];
const finished = g ? g.finishReason === 'STOP' : r.choices?.[0]?.finish_reason === 'stop';
const answerText = g ? (g.content?.parts ?? []).map((p) => p.text ?? '').join('') : r.choices?.[0]?.message?.content;
const u = r.usageMetadata;
const usage = u ? { prompt_tokens: u.promptTokenCount, completion_tokens: (u.candidatesTokenCount ?? 0) + (u.thoughtsTokenCount ?? 0), total_tokens: u.totalTokenCount }
  : (r.usage ?? {});
const TYPES = ['Decision', 'To-do', 'Still open', 'Reminder'];
const txt = (v) => (v === null || v === undefined ? '' : String(v)).trim();
let problem = '';
let data = null;
if (!finished) {
  problem = "The AI's answer was cut off before it finished.";
} else {
  try { data = JSON.parse(txt(answerText).replace(/^```(json)?\s*/i, '').replace(/```\s*$/, '')); }
  catch (e) { problem = "The AI's answer could not be read."; }
}
// Some models answer with just the list of rows and no wrapper (Gemini did, on the weekly service meeting). Accept both.
if (!problem && Array.isArray(data)) data = { rows: data };
if (!problem && (!data || !Array.isArray(data.rows) || data.rows.length === 0)) problem = "The AI's answer had no rows.";
// Date check, done by code because an AI can write a wrong date that looks right ("Sat 1/21/27" when 1/21/27 is a Thursday).
// Every "weekday M/D/YY" in a row is checked against the real calendar; a mismatch gets a note for the manager.
const dateNotes = (text) => {
  const notes = [];
  const re = /\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*\.?,?\s+(\d{1,2})\/(\d{1,2})\/(\d{2})\b/g;
  let m;
  while ((m = re.exec(text)) !== null) {
    const day = DateTime.fromObject({ year: 2000 + Number(m[4]), month: Number(m[2]), day: Number(m[3]) });
    const shown = `${m[2]}/${m[3]}/${m[4]}`;
    if (!day.isValid) notes.push(`Date check: ${shown} is not a real date. Fix the date.`);
    else if (day.toFormat('ccc') !== m[1]) notes.push(`Date check: ${shown} is a ${day.toFormat('ccc')}, not a ${m[1]}. Fix the date.`);
  }
  return notes;
};
let rows = [];
if (!problem) {
  rows = data.rows.filter((x) => x && txt(x.what)).map((x) => {
    const type = txt(x.type);
    const notes = [txt(x.check)];
    if (!TYPES.includes(type)) notes.push('The AI gave this row a type the sheet does not use.');
    notes.push(...dateNotes(txt(x.what) + ' | ' + txt(x.due)));
    return { type, what: txt(x.what), owner: txt(x.owner), due: txt(x.due),
             check: notes.filter(Boolean).join(' '), flag: /sensitive/i.test(txt(x.flag)) ? 'SENSITIVE' : '' };
  });
  if (rows.length === 0) problem = "The AI's answer had no rows.";
}
return [{ json: { ok: !problem, problem, meeting: txt(data?.meeting) || 'Meeting, ' + $('Build the AI request').first().json.meeting_date,
  rows, model: r.model ?? r.modelVersion ?? '', prompt_tokens: usage.prompt_tokens ?? null, completion_tokens: usage.completion_tokens ?? null,
  total_tokens: usage.total_tokens ?? null } }];
