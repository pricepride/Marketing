# Press Release

**FOR IMMEDIATE RELEASE**

---

## Ollama Adds Support for Gemma 4 12B, Bringing Google DeepMind's Latest Open-Weight Model to Local Hardware

*128,000-token context window and native multimodal capabilities now available offline with a single terminal command*

**June 9, 2026** — Ollama today announced support for Gemma 4 12B, the latest model in Google DeepMind's Gemma open-weight model family. Developers can now run Gemma 4 12B entirely on local hardware — including consumer laptops, workstations, and edge devices — without sending data to external servers or requiring an internet connection.

Gemma 4 12B is available immediately via:

```bash
ollama run gemma4:12b
```

**About Gemma 4 12B**

Gemma 4 12B features a 128,000-token context window, native multimodal reasoning across images and text, and instruction-tuning optimized for chat, code generation, and agentic tasks. At 12 billion parameters, it delivers performance competitive with significantly larger models while remaining practical for local deployment on Apple Silicon Macs, NVIDIA GPUs with 16GB or more of VRAM, AMD GPUs, and CPU-only systems.

**Privacy and Control by Design**

Running Gemma 4 12B locally means inference occurs entirely on the user's own hardware. No prompts, documents, or outputs are transmitted to external servers. This makes Gemma 4 12B via Ollama particularly well-suited for:

- Enterprise and regulated industries handling sensitive data
- Developer tooling that processes proprietary codebases
- Research applications requiring reproducibility and auditability
- Any workflow where cost predictability or offline access is required

**Developer-First Integration**

Ollama exposes an OpenAI-compatible REST API on `localhost:11434`, allowing developers to integrate Gemma 4 12B into existing applications built on LangChain, LlamaIndex, the OpenAI Python client, or any HTTP client with minimal code changes. Quantized variants (`gemma4:12b-q4` and `gemma4:12b-q8`) are available for systems with constrained VRAM.

**Availability**

Gemma 4 12B is available today on Ollama for macOS, Linux, and Windows. Full documentation is available at [ollama.com/library/gemma4](https://ollama.com/library/gemma4).

---

**About Ollama**

Ollama makes it simple to run large language models locally. With support for over 100 models, a one-line install, and an OpenAI-compatible API, Ollama is used by hundreds of thousands of developers to build private, fast, and cost-effective AI applications.

**Media Contact**

press@ollama.com

---

*Gemma is a trademark of Google LLC. All other trademarks are the property of their respective owners.*
