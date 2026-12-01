# Paperwork intake workflow v0.2: what each block does

The n8n workflow "Kettle Creek - Paperwork Intake v0.2" ([paperwork-intake-v0.2.json](paperwork-intake-v0.2.json)) takes one supplier invoice or technician work order at a time, as a PDF or a photo. AI reads the needed fields, fixed rules check them, and the document waits in a review table for a person. Nothing reaches the books. All data is synthetic, from a fictitious company, Kettle Creek Heating & Plumbing.

The design in one line: AI reads, rules check and decide, a person approves.

Every file ends with one of four statuses:

| Status | Meaning | Where it goes |
|---|---|---|
| review | New document, all checks passed | Review table, waiting for a person |
| revision | Same sender and number as an earlier document, but the content changed | Review table; both versions kept and the change flagged |
| duplicate | Already received | File log only; no new row |
| exception | Something needs a person: a check failed, the AI couldn't read it, or the file won't open | File log with the reason |

The workflow writes to three tables:
- kc file log: one row for every file received, with its status and reason. No file disappears without a trace.
- kc documents: one row per document that lands in review or revision.
- kc line items: one row per part or labor line, linked to its document.

## The path at a glance

1. A file arrives through the form and gets a fingerprint.
2. If that exact file was seen before, it's logged as a duplicate and stops. No AI is used.
3. Otherwise it goes to one of three AI readers, depending on the file: printed PDF, phone scan or photo.
4. Fixed rules check what the AI read. Any problem means exception.
5. A second check compares the facts with earlier documents: new, resend or revision.
6. The document and its lines are written to the review tables, and every path ends in the file log.

The tables below follow the canvas from left to right. "n8n block" is the name to search for when adding the block in n8n.

## 1. Front door

| Block | n8n block | What it does |
|---|---|---|
| Paperwork drop form | Form Trigger (On form submission) | Takes one file per submission: PDF, JPG or PNG. The form answers only when the workflow finishes |
| Prepare file | Code | Names the file "data", stamps a tracking ID (kc- plus the run number) and the time received, and holds the three AI model names in one place, so a model can be swapped in one spot |
| Fingerprint file | Crypto | Makes a SHA-256 fingerprint of the file's bytes. An identical file always gets an identical fingerprint |
| Same file seen before | Data table (row exists) | Looks the fingerprint up in the file log. Found means this exact file came in before |
| Mark: same file again | Edit Fields (Set) | Sets status duplicate, reason "Same file already received", and sends it to the file log. No AI is used |
| New file | Data table (row does not exist) | The other side of the same check: the fingerprint isn't in the log, so the file carries on |
| Restore file | Code | Fixes an n8n quirk: the table lookup drops the attached file, so this puts it back from Prepare file |

## 2. Reading

| Block | n8n block | What it does |
|---|---|---|
| Route by file type | Switch | PDF one way, JPG or PNG photo another, anything else to Mark: unsupported type |
| Mark: unsupported type | Edit Fields (Set) | Status exception, reason "Unsupported file type: only PDF, JPG and PNG" |
| Read PDF text | Extract From File | Pulls the text layer out of a PDF. If the file won't open, it takes the error path |
| Mark: file won't open | Edit Fields (Set) | Status exception, reason "Unreadable file: it would not open". A damaged file still gets a status |
| PDF has text? | If | More than 30 characters of text means a printed PDF, which goes to the text reader. Less means a phone scan (a picture inside a PDF), which goes to Gemini |
| Build text request | Code | Wraps the PDF's text in the shared prompt for Groq |
| Read text (Groq) | HTTP Request | Groq gpt-oss-120b reads the text and answers in JSON |
| Restore file for scan | Code | Puts the file back again (Extract From File also drops it) |
| Build scan request | Code | Wraps the whole scan PDF in the shared prompt for Gemini |
| Read scan (Gemini) | HTTP Request | Gemini 3.5 Flash-Lite reads the scanned page and answers in JSON |
| Build photo request | Code | Wraps the photo in the shared prompt for Groq vision |
| Read photo (Groq vision) | HTTP Request | Groq qwen3.8-27b reads the photo and answers in JSON |
| Mark: reading failed | Code | If a reader still fails after 3 tries (rate limit, bad key, timeout or service down): status exception, reason "AI reading failed" plus the error |

The shared prompt asks every reader for the same fields: document type, sender, number, date, job number, customer, technician, subtotal, tax, total, signed yes/no, flags (no charge, warranty, callback, bill landlord, paid cash), any problem (more than one document, continued on the back, back of a form, unreadable), and the lines.

## 3. Rules (no AI)

| Block | n8n block | What it does |
|---|---|---|
| Parse reading | Code | Turns Groq's and Gemini's different answer formats into the same fields. An answer that isn't readable JSON becomes a problem, not a crash |
| Check fields | Code | Cleans formats first (dates to YYYY-MM-DD, flag words to the fixed list, sender names matched to the approved list). Then checks for a reading problem, a document type that isn't entered (statement, packing slip, other), a missing required field, an unknown sender, line math, total math, and more than 12 labor hours on one visit. Also builds the document key (sender + number) and a content fingerprint of the facts |
| Passed checks? | If | Any problem means status exception, straight to the file log with every reason listed. No problems means it carries on |
| Find same sender and number | Data table (get) | Looks the document key up in kc documents |
| Decide new, resend or revision | Code | No match: review. A match with the same content fingerprint: duplicate. A match with different content: revision, all versions kept. Any flags are added to the reason, because a person decides billing |
| Add to review sheet? | If | Duplicates skip writing and go to the file log. Everything else carries on |
| Write document | Data table (insert) | One row in kc documents |
| Split line items | Code | Turns the document's lines into one item per part or labor line, linked by file fingerprint and document key |
| Write line items | Data table (insert) | One row per line in kc line items |
| Mark: added | Edit Fields (Set) | Carries the final status and reason (review or revision) to the log |
| Write file log | Data table (insert) | Every path ends here: one row per file with its status and reason |

## Two duplicate checks

- The byte check (Same file seen before) runs first, before any AI. It catches an exact resend of the same file, even if the first copy failed to read.
- The facts check (Decide new, resend or revision) runs last. It compares the content fingerprint: document type, sender, number, date, total, flags and line amounts. Wording and spelling don't count. The same paper sent as a scan and then as a photo is a different file, so only this check can catch it, and only if the AI reads both copies the same way.

## Settings

- Readers: temperature 0. Groq answers in JSON mode with low reasoning effort on the text model, and Gemini answers as JSON.
- Each reader makes up to 3 tries, 5 seconds apart, with a 120-second timeout, then goes to Mark: reading failed.
- API keys live in n8n's credential store (Groq, and Google Gemini), not in the workflow file.
- The tracking ID (kc- plus the run number) is in every log row, so a file can be traced to its run.

## Known limitation

The printed-PDF path reads only the text layer. Anything drawn on the page, such as a signature on a digitally signed PDF, is invisible to it. Paper forms arrive as scans or photos and go to readers that see the whole page, so this matters only if a client sends digitally signed PDFs. Found November 30, 2026; see [run1-predictions.md](../evaluation/run1-predictions.md).
