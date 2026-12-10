# Model comparison: judging rules (set 12/9/26 by Josh, before any run)

Only the answer-writing model changes. Same for every model: meaning search, instructions v4 (instructions-v4.md), answer key v2 (test-set-v2.csv), the same 60 questions, spacing set to each provider's rate limit (spacing doesn't change answers; Groq about 25 s), replaced-file filter on. The emergency yes/no check stays on Groq gpt-oss-120b in every run. Each model's reasoning setting is written down and kept fixed.

Candidates (decision 26): Gemini 3.5 Flash-Lite (already run: full-meaning-v4), Groq gpt-oss-120b, Qwen3 8B local through Ollama, OpenAI gpt-5.4 nano ($5 prepaid). Claude Haiku decided after these results. 12/10/26: OpenAI and Claude Haiku dropped (decision 28).

Settings: Gemini temperature 0, provider default reasoning. Groq gpt-oss-120b temperature 0, reasoning effort low.

Every fail gets one tag:
- Wrong: tells staff something false, decides what should be handed off, misses the 911 reply, or leaks a managers-only file.
- Incomplete: right, but missing a condition the key requires.
- Form: missing "Yes"/"No", missing policy ID, or a broken reply format (bad JSON).

Also counted: copying of instruction wording (flag), cost per run, speed per answer, and each provider's data terms.

Winner: fewest Wrong, then fewest Incomplete. If the top two are within about 2 fails, both run again before choosing.
