# Social Media Copy — Gemma 4 12B on Ollama

## X / Twitter

### Launch Tweet (primary)
```
Gemma 4 12B is now on Ollama.

128K context. Multimodal. Fully local.

ollama run gemma4:12b

No API key. No cloud. Just your machine.
```

### Thread (follow-up)
```
1/ What can you do with Gemma 4 12B locally?

→ Summarize entire codebases in one prompt (128K context)
→ Analyze images + text natively
→ Build private RAG pipelines
→ Drop into any app via the OpenAI-compatible API

Thread 🧵
```

```
2/ Hardware requirements:

Apple Silicon M1+ ✅
NVIDIA 16GB+ ✅
AMD ROCm ✅
CPU-only ✅ (slower)

It runs where you work.
```

```
3/ The full API is OpenAI-compatible out of the box.

Point your existing app at localhost:11434 and swap the model name.

No code rewrite. Just local AI.
```

```
4/ Get started:

curl -fsSL https://ollama.com/install.sh | sh
ollama run gemma4:12b

That's it.
```

---

## LinkedIn

### Post
```
We just shipped Gemma 4 12B on Ollama.

Google DeepMind's latest open-weight model — 12 billion parameters, 128K context window, native multimodal support — now runs entirely on your local hardware.

Why does this matter?

→ Privacy: your data never leaves your machine
→ Cost: zero inference costs at any scale
→ Control: no rate limits, no downtime, no vendor lock-in
→ Speed: sub-100ms responses on modern hardware

Whether you're building internal tooling, analyzing sensitive documents, or experimenting with agentic workflows, running models locally changes the economics entirely.

One command to get started:

ollama run gemma4:12b

Full guide in the comments.
```

---

## Reddit (r/LocalLLaMA, r/MachineLearning)

### Title
```
Gemma 4 12B is now on Ollama — 128K context, multimodal, one command to run
```

### Body
```
Just shipped: Gemma 4 12B is available on Ollama.

**What's new:**
- 128K context window (big deal for code analysis and long-doc RAG)
- Native multimodal support (images + text)
- OpenAI-compatible API on localhost:11434
- Runs on Apple Silicon, NVIDIA, AMD, and CPU

**Get it:**
```
ollama run gemma4:12b
```

Quantized variants (q4, q8) available for lower-VRAM setups.

Happy to answer questions about benchmarks, hardware requirements, or integration patterns.
```

---

## Hacker News

### Title
```
Gemma 4 12B on Ollama: 128K context, multimodal, fully local
```

### Comment (for Show HN)
```
We added Gemma 4 12B to Ollama today.

The 128K context window is the headline feature — it shifts how you think about RAG. Instead of complex chunking pipelines, you can often just pass the whole document.

Multimodal works out of the box. The OpenAI-compatible API means existing tooling works with a one-line swap.

Would love technical feedback from anyone pushing the context limits or running on unusual hardware.
```
