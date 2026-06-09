# Landing Page Copy — Gemma 4 12B on Ollama

---

## Hero Section

**Headline:**
Gemma 4 12B. Local. Private. One command.

**Subheadline:**
Google DeepMind's most capable open-weight model runs entirely on your hardware — no API key, no cloud, no limits.

**CTA:**
`ollama run gemma4:12b`

**Supporting copy:**
Free. Open source. Works offline.

---

## Feature Strip

**128K Context**
Analyze entire codebases, long documents, and extended conversations without losing context.

**Multimodal**
Reason over images and text natively. Vision built in, not bolted on.

**Fully Local**
Your data never leaves your machine. No egress. No logs. No vendor.

**OpenAI-Compatible API**
Drop into any existing stack. Change one line of code.

---

## How It Works Section

**Title:** Up and running in 60 seconds

**Step 1 — Install Ollama**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```
Available for macOS, Linux, and Windows.

**Step 2 — Run Gemma 4 12B**
```bash
ollama run gemma4:12b
```
Model downloads automatically. ~8GB.

**Step 3 — Build**
```python
from openai import OpenAI
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
```
Your existing code. Your local model.

---

## Social Proof Section

**Headline:** Trusted by developers building what's next

*[Testimonials / logos placeholder]*

---

## Use Cases Section

**Title:** What will you build?

**Code Intelligence**
Review, refactor, and document entire projects. 128K context means your whole codebase fits in one prompt.

**Private Document Analysis**
Process contracts, reports, and research without sending a single byte to the cloud.

**Local RAG**
Build retrieval-augmented pipelines that run offline. No OpenAI bill. No data exposure.

**Multimodal Apps**
Combine image analysis with language reasoning. Charts, screenshots, diagrams — Gemma 4 understands them all.

**Agents & Automation**
Run agentic workflows locally. Full tool-use support with no latency from round-trips to an external API.

---

## Technical Specs Section

**Title:** Built for your hardware

| Platform | Requirement | Acceleration |
|---|---|---|
| Apple Silicon | M1 or later | Metal |
| NVIDIA | 16GB+ VRAM recommended | CUDA |
| AMD | ROCm supported | ROCm |
| CPU | Any modern CPU | AVX2 |

**Quantized variants available:**
- `gemma4:12b` — full precision (recommended)
- `gemma4:12b-q8` — 8-bit quantized (~10GB)
- `gemma4:12b-q4` — 4-bit quantized (~7GB)

---

## FAQ Section

**Do I need a GPU?**
No. Gemma 4 12B runs on CPU-only systems, though a GPU significantly improves speed.

**Is this the full model?**
Yes. The same weights released by Google DeepMind, unmodified.

**Can I use this in production?**
Yes. Gemma 4 is released under the Gemma Terms of Use, which permits commercial use.

**What's the context window?**
128,000 tokens — enough for long documents, large codebases, and extended conversations.

**How do I integrate it with my app?**
Ollama runs an OpenAI-compatible API on `localhost:11434`. Any OpenAI SDK works out of the box.

---

## Final CTA Section

**Headline:** Start in 60 seconds. No account required.

```bash
ollama run gemma4:12b
```

[View documentation] [See all models] [GitHub]
