# Demo videos

Every build ends with a short screen recording (decision 3 in [CURRENT_STATE.md](../CURRENT_STATE.md)). This folder holds one record per video: the business problem, what the video proves, the shot list, what must never appear, and the claim limits. From DEMO-02 on, the record is written **before** recording, so the recording follows a plan.

**How this connects to marketing:** this public folder holds the facts. The title, keywords, voice-over script, edit notes, and publishing status live in Josh's private marketing repository (`scripts/`), which reads this folder directly. Nothing is copied between the two; each marketing script page links to its record here.

| ID | Shows | Build | Recorded | Raw | Status |
|---|---|---|---|---|---|
| [DEMO-01](demo-01-duplicate-handling.md) | A resent form is counted, not saved twice; an unknown source is refused | [Rivertown lead intake](../cases/rivertown-lead-intake/), Power Automate + Dataverse | 2026-10-17 | 3:30, silent, MP4 | Raw recorded; editing and voice in the marketing track |
| [DEMO-02](demo-02-approval-before-reply.md) | A person signs off before the first reply goes out; no answer marks the lead overdue | [Rivertown lead intake](../cases/rivertown-lead-intake/), Power Automate + Dataverse + Approvals | 2026-10-18 | 10:48, silent, MP4 | Raw recorded; editing and voice in the marketing track |
| [DEMO-03](demo-03-failure-alert.md) | A breakdown raises an alert; a normal lead and a slow team lead don't | [Rivertown lead intake](../cases/rivertown-lead-intake/), Power Automate + Dataverse + Approvals | 2026-11-03 | silent, MP4 | Raw recorded; editing and voice in the marketing track |
| [DEMO-04](demo-04-handbook-helper.md) | Staff get handbook answers and file time off without calling the office | [Bluffside Handbook Helper](../cases/bluffside-handbook-helper/), Copilot Studio + agent flow | 2026-11-08 | silent, MP4 | Raw recorded; editing and voice in the marketing track |
| [DEMO-05](demo-05-inbox-triage.md) | The inbox sorts itself, drafts wait for approval, a hidden instruction and a resend change nothing | [Driftless inbox triage](../cases/driftless-inbox-triage/), Power Automate + AI Builder + Dataverse | 2026-12-01 | MP4 | Raw recorded |
| [DEMO-06](demo-06-paperwork-intake.md) | A handwritten work order becomes a checked spreadsheet row; a resend is entered once; an unknown supplier goes to a person | [Kettle Creek paperwork intake](../cases/invoice-review-queue/), n8n + Groq and Gemini + Google Sheets | 2026-12-04 | MP4 | Raw recorded |
| [DEMO-07](demo-07-handbook-private-files.md) | Pay ranges stay managers-only; a question the handbook can't answer is flagged for the office manager | [Bluffside knowledge search](../cases/bluffside-knowledge-search/), n8n + Groq + Ollama | 2026-12-17 | MP4 | Raw recorded |

## New record checklist

Copy the headings from DEMO-01. Before recording, fill in: the business problem, what it proves, the shot list (on screen, proof to see), must never appear, claim limits, and the re-shoot setup. Each record also carries a plain name and the script (a first-draft voice-over), so Josh only has to record. No file names or timestamps needed afterward.

Raw footage lives on Josh's computer in `Videos\Demos`, named `DEMO-NN_raw_YYYY-MM-DD.mp4` (remuxed from OBS's MKV in OBS: File > Remux Recordings).
