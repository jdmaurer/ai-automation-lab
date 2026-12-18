// The handbook assistant crashed. Say which run, where it stopped and the error,
// so the failure can be looked up in Executions without rerunning anything.
const e = $json.execution ?? {};
const w = $json.workflow ?? {};
const when = DateTime.now().setZone('America/Chicago').toFormat('ccc LLL d, h:mm a');
const text = [
  `The Bluffside handbook assistant stopped with an error (${when} Central).`,
  '',
  `Workflow: ${w.name ?? 'unknown'}`,
  `Run: ${e.id ?? 'unknown'}`,
  `Stopped at: ${e.lastNodeExecuted ?? 'unknown'}`,
  `Error: ${(e.error?.message ?? 'no message').toString().slice(0, 300)}`,
  e.url ? `Open the run: ${e.url}` : '',
  '',
  'What it means: the person who asked got no answer, and the question may not be in the ask log.',
  'First checks: is n8n running, and is Ollama running (it powers the search)? Then open the run.',
].filter((l) => l !== null).join('\n');
return [{ json: { subject: `Bluffside handbook assistant crashed: ${w.name ?? 'workflow'}`, text } }];
