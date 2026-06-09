# Email Campaign — Gemma 4 12B Launch

---

## Email 1: Launch Announcement

**Subject:** Gemma 4 12B is here — run it now with one command
**Preview text:** 128K context. Multimodal. Fully local. No API key required.

---

Hi [First Name],

Big news: **Gemma 4 12B is now available on Ollama.**

Google DeepMind's latest open-weight model — and one of the most capable at this size — runs entirely on your local hardware. No cloud. No API key. No usage fees.

**What you get:**
- 128,000 token context window
- Native image + text reasoning
- Instruction-tuned for chat, code, and agents
- OpenAI-compatible local API

**Get started right now:**

```
ollama run gemma4:12b
```

Already have Ollama? That single command is all you need.

New to Ollama? [Install it here](https://ollama.com/install) — takes under a minute on Mac, Linux, or Windows.

---

**Why local AI?**

Your data stays on your machine. No rate limits. Sub-100ms responses. Runs offline.

For developers building production apps, researchers handling sensitive data, or anyone who's hit a cloud API bill that made them wince — local inference is the answer.

---

[**Run Gemma 4 12B Now →**](https://ollama.com/library/gemma4)

— The Ollama Team

---

## Email 2: Use Case Deep Dive (Day 3)

**Subject:** What 128K context actually unlocks
**Preview text:** You can now pass entire codebases into a single prompt.

---

Hi [First Name],

Three days ago we shipped Gemma 4 12B on Ollama. Today we want to talk about the feature that changes everything: **128,000 token context**.

To put that in perspective:

| Content | Approx. Tokens |
|---|---|
| This email | ~500 |
| A typical novel | ~100,000 |
| A large codebase (50 files) | ~80,000 |
| 6 hours of meeting transcripts | ~90,000 |

Gemma 4 12B can hold all of that in a single prompt.

**What this means in practice:**

**1. Simpler RAG.** Stop spending weeks on chunking strategies. For many use cases, you can pass the entire document directly.

**2. Whole-codebase review.** Ask the model to find bugs, inconsistencies, or security issues across your entire project at once.

**3. Long-form document analysis.** Legal contracts, research papers, financial reports — analyzed end-to-end without losing context between chunks.

**Try it:**

```bash
ollama run gemma4:12b "$(cat your-entire-codebase.txt)"
```

[**Read the full guide →**](https://ollama.com/blog/gemma4-12b)

---

## Email 3: Integration Guide (Day 7)

**Subject:** Drop Gemma 4 into your existing stack in 5 minutes
**Preview text:** OpenAI-compatible API. No code rewrite needed.

---

Hi [First Name],

If you're already using an OpenAI-compatible client in your app, switching to Gemma 4 12B locally is a one-line change.

**Python (openai library):**

```python
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"  # required but unused
)

response = client.chat.completions.create(
    model="gemma4:12b",
    messages=[{"role": "user", "content": "Your prompt here"}]
)
```

**LangChain:**

```python
from langchain_ollama import ChatOllama

llm = ChatOllama(model="gemma4:12b")
```

**LlamaIndex:**

```python
from llama_index.llms.ollama import Ollama

llm = Ollama(model="gemma4:12b", base_url="http://localhost:11434")
```

That's it. Your prompts, your chains, your agents — all running locally.

[**See the full integration docs →**](https://ollama.com/docs)

Questions? Reply to this email — we read every one.

— The Ollama Team
