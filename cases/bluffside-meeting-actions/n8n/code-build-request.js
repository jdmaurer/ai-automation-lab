// Build the one request sent to the AI. The instructions are word for word from n8n/instructions-v1.txt.
// The weekday is worked out here, by code, so the AI starts its date math from a day that is known to be right.
const INSTRUCTIONS = "List the decisions, to-dos and open questions from this meeting's transcript, one row each. A manager will read each row once and choose whether it goes on the team's task list. Include every decision and to-do, each said only once. A decision that is just one person's job is only a To-do. Still open holds only what has no to-do. Give a to-do's reason inside the to-do, in a few words.\n\nRules\n1. Use only names and dates that were said. Otherwise write Unclear or No date said, and explain each Unclear in that row's check. With no speaker names, name an owner only when a name is said out loud.\n2. If a plan changed, give where it ended up and note the change.\n3. Ideas nobody agreed to go under Still open. Reminders of existing rules are Reminder rows.\n4. Leave out small talk, jokes, and personal, family or health details. If someone will be out, say only that. A real to-do said during small talk still counts.\n5. Pay, a problem with one person's work, or anything said to keep quiet stays in, with SENSITIVE in that row's flag. Flag nothing else.\n6. Write dates like Fri 3/5/27, worked out from the meeting date, then the words said.\n7. Fill a row's check only with what the manager must fix or confirm. Don't repeat what the row already says.\n\nThe example is from a different company. Copy its layout and its short, plain style, never its content. Answer with JSON only.\n\nEXAMPLE\n\n{\"meeting\":\"Office staff meeting, Tue 3/2/27\",\"rows\":[\n{\"type\":\"Decision\",\"what\":\"Saturday hours start Sat 4/3/27. (First said 3/20/27; changed later in the meeting.)\"},\n{\"type\":\"Decision\",\"what\":\"Keep the current phone vendor through June.\"},\n{\"type\":\"Decision\",\"what\":\"New front-desk hires start at $19 an hour.\",\"flag\":\"SENSITIVE\"},\n{\"type\":\"To-do\",\"what\":\"Post the Saturday schedule.\",\"owner\":\"Pat\",\"due\":\"Fri 3/5/27 (said \\\"by Friday\\\")\"},\n{\"type\":\"To-do\",\"what\":\"Call the sign shop about the door sign.\",\"owner\":\"Unclear\",\"due\":\"No date said\",\"check\":\"Lee and Sam both offered; nobody settled it.\"},\n{\"type\":\"To-do\",\"what\":\"Send the customer survey.\",\"owner\":\"Sam\",\"due\":\"week of Mon 3/8/27 (said \\\"next week\\\")\",\"check\":\"No day was said. Pick one.\"},\n{\"type\":\"To-do\",\"what\":\"Get the mileage log from Chris.\",\"owner\":\"Lee\",\"due\":\"Mon 3/8/27 (said \\\"Monday\\\")\",\"check\":\"Chris wasn't at the meeting and may not know.\"},\n{\"type\":\"To-do\",\"what\":\"Cover the front desk while Lee is out.\",\"owner\":\"Sam\",\"due\":\"Thu 3/4/27 (said \\\"Thursday\\\")\"},\n{\"type\":\"Still open\",\"what\":\"A second van: raised, no decision.\"},\n{\"type\":\"Reminder\",\"what\":\"Lock the supply room at the end of the day.\"}\n]}\n\nEND OF EXAMPLE";
const form = $('Meeting form').first().json;
const s = $('Settings').first().json;
const d = DateTime.fromISO(String(form['Meeting date'] ?? '').slice(0, 10), { zone: 'America/Chicago' });
if (!d.isValid) throw new Error('The meeting date is not a date: ' + form['Meeting date']);
const meetingDate = d.toFormat('ccc L/d/yy');   // like Mon 1/11/27
// A calendar the AI can look dates up in, so it never has to do date arithmetic (run 1 had 12 wrong dates).
// Eight weeks, starting with the Monday of the meeting's week, one week per line.
const monday = d.startOf('week');
const weeks = [];
for (let w = 0; w < 8; w++) {
  const days = [];
  for (let k = 0; k < 7; k++) days.push(monday.plus({ days: w * 7 + k }).toFormat('ccc L/d/yy'));
  weeks.push(days.join(', '));
}
const calendar = "Calendar (look dates up here; don't work them out):\n" + weeks.join('\n');
const transcript = String(form['Transcript'] ?? '').trim();
if (transcript.length < 200) throw new Error('The transcript is too short to be a meeting.');
const user = 'Meeting date: ' + meetingDate + '\n' + calendar + '\nTranscript:\n' + transcript;
// Same instructions and same message for either AI service; only the wrapper differs.
const useGemini = String(s.model).startsWith('gemini');
const str = { type: 'STRING' };
// propertyOrdering keeps the fields in the same order as the example. Without it Gemini wrote them in A-to-Z order
// and ran the due date and the check note into the Owner cell (12/20/26).
const SHAPE = { type: 'OBJECT', required: ['meeting', 'rows'], propertyOrdering: ['meeting', 'rows'], properties: { meeting: str, rows: { type: 'ARRAY', items: {
  type: 'OBJECT', required: ['type', 'what'], propertyOrdering: ['type', 'what', 'owner', 'due', 'check', 'flag'], properties: {
    type: { type: 'STRING', enum: ['Decision', 'To-do', 'Still open', 'Reminder'] },
    what: str, owner: str, due: str, check: str, flag: str } } } } };
const request = useGemini
  ? { systemInstruction: { parts: [{ text: INSTRUCTIONS }] }, contents: [{ role: 'user', parts: [{ text: user }] }],
      // The answer's shape is fixed by a schema, not left to the example: without it Gemini sent a bare list
      // once and a list with a stray bracket once (12/20/26), and both were refused by the check.
      generationConfig: { temperature: 0, responseMimeType: 'application/json', responseSchema: SHAPE } }
  : { model: s.model, temperature: 0, reasoning_effort: s.thinking,   // low, medium or high: how much the AI works it out first
      response_format: { type: 'json_object' },
      messages: [{ role: 'system', content: INSTRUCTIONS }, { role: 'user', content: user }] };
return [{ json: { meeting_date: meetingDate, transcript_chars: transcript.length, model: s.model, use_gemini: useGemini, request } }];
