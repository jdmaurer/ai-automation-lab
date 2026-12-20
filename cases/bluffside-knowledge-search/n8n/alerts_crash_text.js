// A Bluffside workflow crashed. Say which run, where it stopped and the error,
// so the failure can be looked up in Executions without rerunning anything.
// The first line and the "what it means" lines depend on which workflow it was (12/20/26: meeting actions added).
const e = $json.execution ?? {};
const w = $json.workflow ?? {};
const when = DateTime.now().setZone('America/Chicago').toFormat('ccc LLL d, h:mm a');
const meeting = /Meeting actions/i.test(w.name ?? '');
const who = meeting ? 'The Bluffside meeting actions workflow' : 'The Bluffside handbook assistant';
const means = meeting
  ? ['What it means: a meeting may be only partly added to the manager list, or not added at all, and the manager may not know.',
     'First checks: is n8n running, and is the Google Sheets sign-in still good (in the lab it ends every 7 days)? Then open the run. Before that meeting is submitted again, look at the bottom of the manager list: its rows may already be there.']
  : ['What it means: the person who asked got no answer, and the question may not be in the ask log.',
     'First checks: is n8n running, and is Ollama running (it powers the search)? Then open the run.'];
const text = [
  `${who} stopped with an error (${when} Central).`,
  '',
  `Workflow: ${w.name ?? 'unknown'}`,
  `Run: ${e.id ?? 'unknown'}`,
  `Stopped at: ${e.lastNodeExecuted ?? 'unknown'}`,
  `Error: ${(e.error?.message ?? 'no message').toString().slice(0, 300)}`,
  e.url ? `Open the run: ${e.url}` : '',
  '',
  ...means,
].filter((l) => l !== null).join('\n');
const subject = meeting ? `Bluffside meeting actions crashed: ${w.name}` : `Bluffside handbook assistant crashed: ${w.name ?? 'workflow'}`;
return [{ json: { subject, text } }];
