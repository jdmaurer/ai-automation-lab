# What others report: which AI for a handbook assistant (checked 2026-12-06)

Josh's ask: don't reinvent the wheel; see what n8n builders and published comparisons say, then check it with our own 60 cases.

Our job is closest to "answer only from the documents given" (grounded answers), so the most relevant public measure is Vectara's hallucination leaderboard (HHEM): how often a model adds things that aren't in the documents it was given. Knowledge quizzes without documents (for example AA-Omniscience) measure something else.

| Model | Vectara hallucination rate | Price per million tokens in/out | Source |
|---|---|---|---|
| OpenAI gpt-5.4 nano | 3.1% | $0.20 / $1.25 | satcove.com summary of Vectara; OpenAI pricing page |
| Gemini 2.5 Flash-Lite | 3.3% | $0.10 / $0.40, free dev tier | same; stackcone.com |
| OpenAI gpt-5.4 mini | 5.5% | $0.75 / $4.50 | same |
| Claude Haiku 4.5 | 9.8% | $1 / $5 | same |
| gpt-oss-120b (our Groq model) | 14.2% | $0.15 / $0.75 on Groq | vdf.ai citing Vectara |
| Gemini 3.5 Flash-Lite (our current default) | not listed for grounding | (paid plan price not checked) | suprmind.ai notes no grounding score yet |
| Claude Haiku 5.5 | not listed on Vectara | $0.10 / $0.50 | Anthropic pricing as reported Oct 2026 |

Patterns reported by several sources:
- Smaller models are often more faithful to the documents than big "thinking" models (codingfleet.com: "the reasoning tax is real").
- Budget picks for document assistants are usually Gemini Flash or Flash-Lite (several cost guides); n8n community posts on local builds point to Qwen3 8B through Ollama as a capable local choice for JSON and document answers.
- Many "best LLM" pages are marketing lists; treat them as leads, not evidence.

What this means for our model comparison (hypothesis to test, not a conclusion):
- Expect gpt-5.4 nano and a Flash-Lite model to stay closest to the handbook, and gpt-oss-120b (Groq) to add more that isn't there. Our silent-handbook cases (U01, U04, N5) and the answer rubric are where that would show.
- Candidates: Gemini Flash-Lite (free), Groq gpt-oss-120b (free, one run a day), OpenAI gpt-5.4 nano ($5 cap), a local model through Ollama (Qwen3 8B is the community pick; slow on the laptop). Possibly Claude Haiku 5.5 if the cap allows.
- Public leaderboards test other people's documents and prompts. Our 60 cases are the test that counts for Bluffside.

## Open-weight models (added 12/6/26, Josh's question)

- gpt-oss-120b (our Groq model) is OpenAI's open-weight model; Groq hosts it.
- Qwen3 8B: Vectara 4.8% (codingfleet.com); n8n community's local pick for JSON and document answers on consumer hardware. Chosen as the local candidate (Ollama on the laptop; expect slow answers without a strong graphics card).
- Bigger open models with low rates (Gemma 4 26B A4B 5.2%, Llama 3.3 70B 4.1%, per vdf.ai) need a 24 GB+ graphics card: a client-server option, not a laptop one.

Model comparison candidates: Gemini Flash-Lite (free, hosted), Groq gpt-oss-120b (open, hosted free), OpenAI gpt-5.4 nano ($5 cap), Qwen3 8B (open, local).

## n8n's own benchmark and practitioner sources (added 12/6/26)

- n8n publishes an official AI benchmark (n8n.io/ai-benchmark) that scores models on n8n-style tasks, including hallucination and structured output (JSON), with cost per run. The page found was about 10 months old, so the newest models may be missing. Best single source for "what works in n8n"; check it again before the model comparison.
- Example rows from it: Qwen3 VL 8B Instruct scored 86 on hallucination and 75 on structured output at about $0.00065 a run; Gemini 3 Flash Preview 91 hallucination, 83 structured output.
- Reddit: the web search didn't return Reddit threads directly. If Josh finds threads (r/n8n, r/LocalLLaMA), paste them in and Claude adds what they report here, marked as practitioner opinion.
- Rule for this file: leaderboards and n8n's benchmark are evidence from other people's tasks; marketing lists are leads only; our 60 cases decide for Bluffside.

## n8n benchmark recheck (12/9/26)
- The live page is gone: n8n.io/ai-benchmark/ now redirects to n8n's home page (checked in the browser pane 12/9/26). Only a search-engine copy about 315 days old was readable.
- That copy has none of our exact models: no Gemini 3.5 Flash-Lite, no GPT-5.4 nano, no plain Qwen3 8B. Nearest entries: Gemini 2.5 Flash-Lite overall 56; Qwen3 VL 8B Instruct overall 63, hallucination 86, speed 19; gpt-oss-120b overall 62, hallucination 37, structured output 25 (higher is better on every column).
- Use: nothing to cut a candidate on. One watch item: gpt-oss-120b scored low on hallucination and structured output there, so check its JSON replies and made-up details closely in our run.
- n8n community thread: results for reasoning models (gpt-oss-120b, Gemini Flash-Lite) swing a lot with the reasoning-effort setting, so record each model's setting and keep it fixed for the comparison.
