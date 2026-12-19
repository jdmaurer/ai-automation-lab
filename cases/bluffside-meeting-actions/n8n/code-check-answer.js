// Decide whether the AI's answer can be trusted as a COMPLETE list.
// A cut-off or unreadable answer writes nothing: a short list that looks finished is worse than no list.
const r = $input.first().json;
const choice = r.choices?.[0] ?? {};
const usage = r.usage ?? {};
const TYPES = ['Decision', 'To-do', 'Still open', 'Reminder'];
const txt = (v) => (v === null || v === undefined ? '' : String(v)).trim();
let problem = '';
let data = null;
if (choice.finish_reason !== 'stop') {
  problem = "The AI's answer was cut off before it finished.";
} else {
  try { data = JSON.parse(txt(choice.message?.content)); }
  catch (e) { problem = "The AI's answer could not be read."; }
}
if (!problem && (!data || !Array.isArray(data.rows) || data.rows.length === 0)) problem = "The AI's answer had no rows.";
let rows = [];
if (!problem) {
  rows = data.rows.filter((x) => x && txt(x.what)).map((x) => {
    const type = txt(x.type);
    const notes = [txt(x.check)];
    if (!TYPES.includes(type)) notes.push('The AI gave this row a type the sheet does not use.');
    return { type, what: txt(x.what), owner: txt(x.owner), due: txt(x.due),
             check: notes.filter(Boolean).join(' '), flag: /sensitive/i.test(txt(x.flag)) ? 'SENSITIVE' : '' };
  });
  if (rows.length === 0) problem = "The AI's answer had no rows.";
}
return [{ json: { ok: !problem, problem, meeting: txt(data?.meeting) || 'Meeting, ' + $('Build the AI request').first().json.meeting_date,
  rows, model: r.model ?? '', prompt_tokens: usage.prompt_tokens ?? null, completion_tokens: usage.completion_tokens ?? null,
  total_tokens: usage.total_tokens ?? null } }];
