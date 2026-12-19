// Tell the person who looks after this tool that a meeting was not added, so the manager does not have to.
const when = DateTime.now().setZone('America/Chicago').toFormat('ccc LLL d, h:mm a');
const text = [
  `A meeting was NOT added to the Bluffside manager list (${when} Central).`,
  '',
  `Meeting: ${$json.meeting ?? 'unknown'}`,
  `Reason: ${$json.problem ?? 'unknown'}`,
  `Run: ${$execution.id}`,
  '',
  'What it means: no rows were written, and the manager was told to try again.',
  'First checks: was the transcript very long (the AI plan has a size limit per minute)? Then open the run in n8n, Executions.',
].join('\n');
return [{ json: { ...$json, subject: 'Bluffside meeting list: a meeting was not added', text } }];
