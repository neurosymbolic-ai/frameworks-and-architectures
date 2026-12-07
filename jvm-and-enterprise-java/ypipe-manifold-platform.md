# YPipe (`Manifold Engine`, `SmartPipes`, `KnowledgePipes` & `Engine Foundry`): Sovereign JVM + Polyglot Neuro-Symbolic Platform

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[YPipe](https://ypipe.com/)** (developed by [iunera](https://www.iunera.com/); **proprietary freeware / Technical Preview** with closed source at [`iunera/ypipe`](https://github.com/iunera/ypipe), paired with open-weight `Apache-2.0` [`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor)) is a **hybrid neuro-symbolic local-first platform (`Kautz Type 3`, `Neuro ⇄ Symbolic`)** built on **Java / Spring Boot / [`Spring AI`](spring-ai.md)** with bundled in-process `ONNX Runtime`, `llama.cpp`, and polyglot `MCP` runtimes. `YPipe` unifies **CPU/NPU neural symbolization**, **declarative ontologies & Zero-ETL SQL (`KnowledgePipes`)**, **visual & declarative YAML workflows (`SmartPipes`)**, and **`AbcDatalog` / `PreconditionGuardTask` symbolic verification (`Manifold Engine`)** in a single air-gapped runtime.

---

## 1. Architectural Subsystems Across the Neuro-Symbolic Loop

1. **In-Process `INT8 ONNX` Symbolizer (`22.0 ms/doc` self-reported on CPU):** Runs [`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor) (`Apache-2.0` weights) directly inside the JVM via `OrtSession` (`148,085 docs/hr` across 3 CPU threads; `0` non-verbatim substring mutations via exact character-offset slicing on `N=20` dosage sentences, while base `INT8 ONNX` recorded `91.7%` numeric recall and `74.4%` Relation F1, or `82.1%` on the large model) alongside **`CodeT5+` (`Salesforce/codet5p-220m` ONNX Seq2Seq)** stated-rule mining into First-Order Logic (`has_status`, preconditions).
2. **`KnowledgePipes` (Declarative Ontologies, Vector Stores & Scoped Read-Only SQL):** Defines `KnowledgeBase`, `KnowledgeModule`, and `KnowledgePipe` assets via GitOps `.ypipe` YAML manifests (`apiVersion: "ypipe.com/v2"`)—enforcing read-only JDBC locks, ontology matrices, and provenance metadata without shadow ETL data duplication.
3. **`Manifold Engine` (`AbcDatalog` `SemiNaiveEngine`, `TruthKernel` & `PreconditionGuardTask`):** Evaluates candidate tool calls against typed parameter contracts, ontology subsumption, and Datalog preconditions via a Behavior Tree `LeafTask` (`PreconditionGuardTask` returning `Status.FAILED`/`SUCCEEDED` over `WorkflowState.activeFactStore()`) and four-state audit tracking (`HallucinationAuditReport.VerificationStatus`: `VERIFIED_TRUE`, `VERIFIED_EXTERNAL_DB`, `HALLUCINATED`, `UNVERIFIED`). On the `3,829`-test [UC Berkeley Function Calling Leaderboard (`BFCL V4`)](https://gorilla.cs.berkeley.edu/leaderboard.html), `YPipe + Qwen3.5-0.8B` achieved **`38.22%` overall executed practical accuracy** (`1,391/3,639` executed cases; `36.33%` across all `3,829` cases) and **`62.97%` on `Live Irrelevance`**—outperforming `Llama-3.3-70B-Instruct` (`31.90%` overall executed accuracy; `40.38%` `Live Irrelevance`)—while recording `0 (0.0%)` `Missing Required Parameter` execution errors out of `2,248` failures because `PreconditionGuardTask` blocks incomplete calls before execution. However, on the multi-turn abstention suites (`MultiTurn`), `YPipe + Qwen3.5-0.8B` scored **`13.3%`** (`14.00%` [`28/200`] on `BFCL_v4_multi_turn_miss_param` and `0.00%` [`0/10`, early-stopped] on `BFCL_v4_multi_turn_miss_func`), trailing `Llama-3.3-70B-Instruct` (`21.50%` MultiTurn; `14.50%` `miss_param`, `19.00%` `miss_func`), `Qwen3-8B` (`41.75%`), and `Qwen3-32B` (`47.87%`); similarly, `87.50%` on `BFCL_v4_live_relevance` reflects `14/16` (`N=16`) where `Llama-3.3-70B-Instruct` scored `100.00%` and `Qwen3-8B`/`Qwen3-32B` scored `93.75%`.
4. **`SmartPipes` & `Couplings` (`17+` 1-Click MCP Couplings / `37` Bundled Configs):** Visual node-orchestration canvas and bundled `Java`/`Node.js`/`Python` MCP tool isolation.

---

## 2. Declarative `.ypipe` Architecture Pattern (`apiVersion: "ypipe.com/v2"`)

```yaml
# Declarative KnowledgeModule defining ontology matrix, extraction template, parameters, and outputs
# (Composed into kind: YAgent alongside kind: KnowledgeBase; kind: SmartPipe uses spec.triggers, spec.steps, and spec.knowledge)
apiVersion: "ypipe.com/v2"
kind: KnowledgeModule
metadata:
  name: clinical-contraindication-audit
  namespace: clinical
spec:
  ontology_matrix:
    Drug: ["ATC_Code", "Dosage_Mg"]
    Patient: ["eGFR_Value"]
  canonical_mapping:
    metformin: "A10BA02"
  extraction_template:
    entities: ["Drug", "Patient"]
  parameters:
    - name: patientEgfr
      type: integer
      required: true
  outputs:
    - name: auditStatus
      type: string
```

---

## 3. Architecture Profile & Production Trade-Offs

| Dimension | Specification & Engineering Trade-Off |
| :--- | :--- |
| **Kautz Taxonomy Role** | **Type 3 (`Neuro ⇄ Symbolic`) Hybrid Platform** — in-process ONNX symbolization + `CodeT5+` rule mining + `AbcDatalog` `SemiNaiveEngine` & `PreconditionGuardTask` verification |
| **Hardware Footprint** | Runs `100%` offline on standard `16–32 GB` business laptops/servers (`CPU` / `NPU` / optional `GPU`) with `0.8B–32B` local models |
| **Key Strength** | End-to-end turnkey platform (UI + `.ypipe` GitOps manifests + `17+` 1-click MCP couplings / `37` bundled configs + four-state `VerificationStatus` audit logs) enabling `Qwen3.5-0.8B` to outperform `Llama-3.3-70B-Instruct` on overall executed `BFCL V4` practical accuracy (`38.22%` vs `31.90%`) and `Live Irrelevance` (`62.97%` vs `40.38%`) |
| **Trade-Offs** | Proprietary closed-source runtime (`Technical Preview` freeware) rather than an open-source framework or differentiable PyTorch tensor-loss research library (use [`Scallop`](../differentiable-and-probabilistic/scallop.md) or [`DeepProbLog`](../differentiable-and-probabilistic/deepproblog.md) for end-to-end gradient backpropagation), and small local models still trail `8B–70B` models on `BFCL V4` multi-turn workflows (`13.3%` vs `21.50%`–`47.87%`) |
| **Resources & Licenses** | [`ypipe.com`](https://ypipe.com/) · [`iunera/ypipe`](https://github.com/iunera/ypipe) (`Proprietary Technical Preview` freeware) · Open Symbolizer Weights (`Apache-2.0`): [`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor) |
