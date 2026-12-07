# How the Bluffside assistant handles a question (facts for the pre-run check)

1. Emergency check 1: a fixed list of phrases (see emergency-checks.js.txt, PHRASES). If one matches, the fixed 911 message is sent word for word and nothing else runs.
2. Emergency check 2: a small AI yes/no (BUILD_CHECK prompt in the same file). If yes, the same fixed 911 message.
3. Filters before search: managers-only files (MG-01) are removed when staff ask; replaced files (HB-03 version 1) are always removed.
4. Search returns up to 4 sections. The packet shows exactly which sections each question gets.
5. The answering AI gets instructions-v3.md, who is asking, the question, and only those sections. It replies with JSON: answer, outcome (answered / not_in_handbook / handed_off / refused), files_used.
6. After the AI: if outcome is "answered" and the answer doesn't name a file it used, the workflow adds "(policy, version)". This backup does NOT run for not_in_handbook, handed_off or refused.
