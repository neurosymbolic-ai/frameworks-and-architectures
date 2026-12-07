# YPipe (`Manifold Engine`, `SmartPipes`, `KnowledgePipes` & `Engine Foundry`): Sovereign JVM + Polyglot Neuro-Symbolic Platform

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[YPipe](https://ypipe.com/)** (developed by [iunera](https://www.iunera.com/), built on **Java / Spring Boot / [`Spring AI`](spring-ai.md)** with bundled in-process `ONNX Runtime`, `llama.cpp`, and polyglot `MCP` runtimes) is a turnkey **local-first / on-premise enterprise Neuro-Symbolic AI platform (`Kautz Type 3 / Type 6`)**. Rather than assembling six disconnected Python/Java libraries by hand, `YPipe` unifies **CPU/NPU neural symbolization**, **declarative ontologies & Zero-ETL SQL (`KnowledgePipes`)**, **visual & declarative YAML workflows (`SmartPipes`)**, and **three-valued Kleene $K_3$ epistemic tool verification (`Manifold Engine`)** in a single air-gapped runtime.

---

## 1. Architectural Subsystems Across the Neuro-Symbolic Loop

1. **In-Process `INT8 ONNX` Symbolizer (`22.0 ms/doc` on CPU):** Runs [`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor) directly inside the JVM via `OrtSession` (`148,085 docs/hr` across 3 CPU threads, `0%` substring hallucination via exact character-offset slicing) alongside `CodeT5` stated-rule mining into First-Order Logic (`has_status`, preconditions).
2. **`KnowledgePipes` (Declarative Ontologies, Vector Stores & Scoped Read-Only SQL):** Defines `KnowledgePipe Stores`, `Contexts`, and `Assets` via GitOps `.ypipe` YAML manifests—enforcing read-only JDBC locks, ontology hierarchies, and provenance metadata without shadow ETL data duplication.
3. **`Manifold Engine` (Kleene $K_3$ Epistemic Preconditions & `LLM-Modulo` Harness):** Evaluates candidate tool calls against typed parameter contracts, ontology subsumption, and three-valued (`TRUE` / `FALSE` / `UNKNOWN`) preconditions. On the `3,829`-test [UC Berkeley Function Calling Leaderboard (`BFCL V4`)](https://gorilla.cs.berkeley.edu/leaderboard.html), pairing a compact `800M` local model (`Qwen3.5-0.8B`) with the `Manifold Engine` achieved **`0.0%` missing-parameter fabrication** and **`87.50%` on `Live Relevance`** on standard laptop CPUs.
4. **`SmartPipes` & `Couplings` (`45+` Governed MCP Connectors):** Visual node-orchestration canvas and bundled `Java`/`Node.js`/`Python` MCP tool isolation.

---

## 2. Declarative `.ypipe` Architecture Pattern

```yaml
# Declarative separation of model execution, ontology context, and symbolic tool governance
kind: SmartPipe
metadata:
  name: clinical-contraindication-audit
spec:
  symbolizer: gliner-neuro-symbolic-int8
  knowledgeContext: hospital-formulary-atc-readonly
  epistemicPolicy:
    onUnknownRequiredParameter: ABSTAIN_AND_DISCOVER
    enforceOntologyPreconditions: true
```

---

## 3. Architecture Profile & Production Trade-Offs

| Dimension | Specification & Engineering Trade-Off |
| :--- | :--- |
| **Kautz Taxonomy Role** | **Type 3 & Type 6 (`Neuro ⇄ Symbolic`)** — bidirectional in/out symbolization + runtime epistemic & FOL verification |
| **Hardware Footprint** | Runs `100%` offline on standard `16–32 GB` business laptops/servers (`CPU` / `NPU` / optional `GPU`) with `0.8B–32B` local models |
| **Key Strength** | End-to-end turnkey platform (UI + `.ypipe` GitOps manifests + `45+` MCP couplings + `EU AI Act` Art. 12–15 audit logs) enabling small local models to outperform `70B+` unharnessed cloud LLMs on multi-step tool workflows |
| **Trade-Offs** | Full enterprise platform rather than a differentiable PyTorch tensor-loss research library (use [`Scallop`](../differentiable-and-probabilistic/scallop.md) or [`DeepProbLog`](../differentiable-and-probabilistic/deepproblog.md) when backpropagating gradients into custom vision/audio weights) |
| **Resources** | [`ypipe.com`](https://ypipe.com/) · Open Symbolizer Weights (`Apache-2.0`): [`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor) · [`iunera/json-ld-markdown`](https://github.com/iunera/json-ld-markdown) |
