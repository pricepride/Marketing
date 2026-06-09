# Run Gemma 4 Locally — Introducing Gemma 4 12B on Ollama

**Published:** June 9, 2026

Google's most capable open-weight model is now one command away.

---

## What's New

Ollama now supports **Gemma 4 12B**, Google DeepMind's latest multimodal model in the Gemma family. With 12 billion parameters and a 128K context window, Gemma 4 12B delivers frontier-class reasoning, code generation, and multilingual fluency — fully on your hardware, fully private.

```bash
ollama run gemma4:12b
```

That's it. No API keys, no rate limits, no data leaving your machine.

---

## Why Gemma 4 12B?

Gemma 4 12B punches well above its weight class:

- **128K context** — analyze entire codebases, legal documents, or research papers in a single prompt
- **Multimodal input** — reason over images alongside text natively
- **Instruction-tuned** — optimized for chat, tool use, and agentic workflows out of the box
- **Efficient** — runs at full quality on a modern laptop GPU (16GB VRAM) or Apple Silicon Mac

---

## Get Started in 60 Seconds

**1. Install Ollama** (if you haven't already):

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

**2. Pull and run Gemma 4 12B:**

```bash
ollama run gemma4:12b
```

**3. Start building.** Use the OpenAI-compatible REST API on `localhost:11434` to drop Gemma 4 into any existing app:

```python
import requests

response = requests.post("http://localhost:11434/api/chat", json={
    "model": "gemma4:12b",
    "messages": [{"role": "user", "content": "Explain the Rust borrow checker in plain English."}],
    "stream": False
})
print(response.json()["message"]["content"])
```

---

## Use Cases

| Use Case | Why Gemma 4 12B |
|---|---|
| Code review & generation | Strong on reasoning and multi-file context |
| RAG pipelines | 128K window reduces chunking complexity |
| Private document analysis | Runs fully offline — no cloud egress |
| Multimodal apps | Native image understanding |
| Education & research | Free, auditable, fine-tunable |

---

## System Requirements

| Hardware | Status |
|---|---|
| Apple Silicon (M1/M2/M3/M4) | Fully supported via Metal |
| NVIDIA GPU (16GB+ VRAM) | CUDA acceleration |
| AMD GPU (ROCm) | Supported |
| CPU-only | Supported (slower) |

---

## What's Next

The Gemma 4 family continues to grow. Quantized variants (`gemma4:12b-q4`, `gemma4:12b-q8`) are available for lower-VRAM setups. A full multimodal fine-tuning guide is coming shortly.

[**Try it now →**](https://ollama.com/library/gemma4)
