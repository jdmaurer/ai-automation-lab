# H06 incident, rebuilt from the run record only (Dec 4, 2026)

What Jill would see: work order 5205 (Jane, photo) in exceptions, reason "Reading problem: multiple_documents" (tracking ID kc-417, Nov 26).

What the record shows: the photo went to Groq's vision model (qwen3.8-27b). It read the sheet correctly except for the year, then wrongly said the single sheet held more than one document, so the checks sent it to a person.

Second error hidden behind the first: the model read the date as 11/23/25. The sheet says 11/23/2026 (checked against the photo; the last 6 is slightly open and can pass for a 5). The scan of the same sheet (H05) had the right year. The date is part of the content check that tells a resend from a changed version, and it was the only fact that differed, so even without the first error the photo would have counted as a changed version of ticket 5205, not a resend. That means a second row for the same job and a risk of billing it twice.

Cause: the photo reader, not the workflow's rules.

Fix: since v0.3, photos go to Gemini. In run 2 (targeted, 11 cases) H06 was caught as a duplicate.

How it was found: from the file log row and n8n's saved run record. Nothing was resent.
