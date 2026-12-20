// One sheet row per item, in the AI's order. Columns: Added, Meeting, Type, What, Owner, Due, Check, Flag.
// "Your choice" and "Done" are left empty: only a person fills those in.
const a = $json;
const added = DateTime.now().setZone('America/Chicago').toFormat('M/d/yy h:mm a');
const values = a.rows.map((x) => [added, a.meeting, x.type, x.what, x.owner, x.due, x.check, x.flag]);
const n = (f) => a.rows.filter(f).length;
return [{ json: { values, meeting: a.meeting, count: values.length,
  todos: n((x) => x.type === 'To-do'), decisions: n((x) => x.type === 'Decision'),
  flagged: n((x) => x.flag === 'SENSITIVE'), unclear: n((x) => /unclear/i.test(x.owner)),
  bad_dates: n((x) => /Date check:/.test(x.check)),
  prompt_tokens: a.prompt_tokens, completion_tokens: a.completion_tokens, total_tokens: a.total_tokens, model: a.model } }];
