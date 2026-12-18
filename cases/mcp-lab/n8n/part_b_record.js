// Pair each answer with its question and list every tool the agent actually called.
const qs = $('Part B - questions').all().map((i) => i.json);
return $input.all().map((item, i) => {
  const steps = item.json.intermediateSteps ?? [];
  const calls = steps.map((s) => `${s.action?.tool ?? '?'}(${JSON.stringify(s.action?.toolInput ?? {}).slice(0, 120)})`);
  const obsChars = steps.reduce((n, s) => n + String(s.observation ?? '').length, 0);
  return { json: { test: qs[i]?.test, expected: qs[i]?.expected, question: qs[i]?.chatInput,
    tools_called: calls.join(' | ') || '(none)', tool_reply_chars: obsChars,
    answer: String(item.json.output ?? item.json.error ?? '').slice(0, 1500) } };
});
