---
name: local-llms
description: Run large language models locally on your own computer or server, covering why and when (privacy, offline use, cost, experimentation) versus hosted APIs, hardware requirements (VRAM and RAM by model size, Apple Silicon unified memory, CPU-only), choosing open-weight models and licenses, quantization formats (GGUF Q4_K_M, Q5, Q8; GPTQ, AWQ, MLX), runtimes (Ollama, llama.cpp, LM Studio, vLLM, MLX, Jan), OpenAI-compatible local APIs, context length and memory trade-offs, performance tuning (GPU offload layers, batch size, KV cache), embeddings and local RAG, coding assistants with local models, serving to a team, and troubleshooting slow or out-of-memory runs. Use when someone wants to run Llama, Qwen, Mistral, Gemma or similar models locally, pick a model for their hardware, set up Ollama or llama.cpp, or connect a local model to their app.
---

# Running LLMs Locally

## 1. Context

Hardware (GPU model and VRAM, system RAM, Apple Silicon chip and unified memory, OS), use case (chat, coding, RAG over documents, batch processing, agents/tool use), privacy needs, quality expectations, and whether multiple users need access.

**Trade-offs**: local models give privacy, offline use and no per-token cost, but smaller local models are usually less capable than frontier hosted models, and setup/hardware cost is real. For hard reasoning or coding tasks, a hosted model may still be the better tool; hybrid setups are common.

## 2. Hardware rules of thumb

Memory needed ≈ parameters × bytes per weight + KV cache + overhead:
- 4-bit quantization: about 0.5–0.6 GB per billion parameters (a 7–8B model ≈ 5 GB; 14B ≈ 9 GB; 32B ≈ 20 GB; 70B ≈ 40+ GB).
- 8-bit: about 1 GB per billion; 16-bit: about 2 GB per billion.
- Add memory for context (KV cache grows with context length and concurrent requests).
- **Apple Silicon**: unified memory works well (macOS reserves part for the system; a 32 GB Mac comfortably runs up to ~20B-class 4-bit models; 64–128 GB handles larger). **NVIDIA GPUs** are fastest with CUDA; models that don't fit in VRAM can split layers between GPU and CPU at lower speed. **CPU-only** works for small models, slowly.
- Mixture-of-experts models need memory for all weights but compute only active experts (faster than their total size suggests).

## 3. Choosing a model

Popular open-weight families (check the latest versions and benchmarks, which change quickly): Llama (Meta), Qwen (Alibaba), Mistral, Gemma (Google), DeepSeek, Phi (Microsoft), gpt-oss (OpenAI open-weight). Pick by task (general chat, coding-specialized, vision, embeddings), size that fits memory with room for context, and **license** (some restrict commercial use or large companies; read it). Instruction-tuned ("instruct"/"chat") variants for assistants. Test on your own examples rather than trusting leaderboards alone.

## 4. Quantization

- **GGUF** (llama.cpp, Ollama, LM Studio): Q4_K_M is a common quality/size balance; Q5_K_M/Q6_K for better quality; Q8_0 near-lossless; below Q4 quality drops noticeably for small models.
- **MLX** formats for Apple Silicon (mlx-lm).
- **GPTQ/AWQ/FP8** for GPU servers (vLLM, TGI).
Larger model at 4-bit usually beats a smaller model at 8-bit, within memory limits.

## 5. Runtimes

- **Ollama**: easiest; `ollama pull <model>` then `ollama run <model>`; serves an API on `localhost:11434` with an OpenAI-compatible endpoint (`/v1`); Modelfiles customize system prompts and parameters (`num_ctx` for context length; Ollama's default context depends on VRAM (4k under 24 GB), so raise it for long documents with `OLLAMA_CONTEXT_LENGTH` or `num_ctx`).
- **LM Studio**: desktop GUI, model browser, local server.
- **llama.cpp**: maximum control and performance tuning (`llama-server -m model.gguf -ngl 99 -c 8192`); `-ngl` = layers offloaded to GPU.
- **vLLM / SGLang**: high-throughput GPU serving for multiple users (paged attention, continuous batching).
- **MLX (mlx-lm)**: fast on Apple Silicon.
- **Jan, Open WebUI**: chat interfaces over local backends.

## 6. Using the local API

Most runtimes expose an OpenAI-compatible API, so existing SDKs work by changing the base URL:
```python
from openai import OpenAI
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")  # key ignored locally
resp = client.chat.completions.create(
    model="qwen2.5:14b",
    messages=[{"role": "user", "content": "Summarize this paragraph: ..."}],
)
print(resp.choices[0].message.content)
```
Tool calling and structured output (JSON schema) support varies by model and runtime: test reliability.

## 7. Local RAG and embeddings

Local embedding models (e.g. nomic-embed-text, bge, e5 families via Ollama or sentence-transformers), a local vector store (Chroma, LanceDB, Qdrant, pgvector, SQLite-vec), chunking and retrieval as in the rag-llm-apps skill. Keep documents private end to end.

## 8. Coding assistants

Local models can power editor tools (Continue, Cline and others that accept OpenAI-compatible endpoints) for completion and chat; expect weaker performance than frontier models on complex multi-file tasks; use larger coding-tuned models if hardware allows.

## 9. Serving to a team

vLLM or Ollama behind a reverse proxy with authentication (never expose an unauthenticated model server to the internet: exposed Ollama instances are routinely abused), rate limits, monitoring of GPU memory/utilization, and model version pinning.

## 10. Performance tuning

Fit the whole model in GPU memory if possible; reduce context length if memory is tight; use quantized KV cache options where supported; flash attention (llama.cpp `-fa on`; default is auto); batch requests for throughput; on Macs, close memory-heavy apps. Measure tokens/second for prompt processing and generation separately.

## 11. Troubleshooting

- **Out of memory**: smaller quantization or model, shorter context, fewer GPU layers, fewer parallel requests.
- **Very slow**: running on CPU unintentionally (check GPU drivers/CUDA/Metal detection in logs), model spilling to system RAM, huge context.
- **Gibberish or repetition**: wrong chat template (use the runtime's model defaults), too-high temperature, or overly aggressive quantization.
- **Forgets earlier text**: context window too small (raise `num_ctx`/`-c`).

## Output

A hardware assessment, 2–3 model recommendations with sizes, quantization and licenses, setup commands for the chosen runtime, API integration code, RAG or coding-assistant setup if relevant, security notes for serving, tuning steps, and fixes for their problems.
