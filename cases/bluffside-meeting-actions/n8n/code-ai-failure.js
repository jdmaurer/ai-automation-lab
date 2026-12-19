// The AI service refused the request or did not answer (too long for the plan, too many requests, or down).
const e = $json.error ?? {};
const msg = (e.message ?? e.description ?? JSON.stringify(e)).toString().slice(0, 300);
return [{ json: { ok: false, problem: 'The AI service did not accept the request. ' + msg, meeting: 'Meeting, ' + $('Build the AI request').first().json.meeting_date } }];
