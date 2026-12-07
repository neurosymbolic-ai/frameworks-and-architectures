# SymbolicAI (`symai`): Dual-Mode Python Symbols, Operator Algebras, and Design-by-Contract

[← `Frameworks & Architectures` Master List](../README.md) · [📊 Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Most Python LLM wrappers treat language models as untyped string generators, scattering prompt templates and ad-hoc retry loops across application code. **[SymbolicAI (`symai`)](https://github.com/ExtensityAI/symbolicai)** (`BSD-3-Clause`, authored by Dinu, Leoveanu-Condrei, Holzleitner, Zellinger, and Sepp Hochreiter at JKU Linz / ExtensityAI; [`arXiv:2402.00854`](https://arxiv.org/abs/2402.00854), *CoLLAs 2024*) is a native neuro-symbolic Python SDK that reframes LLMs as semantic parsers over polymorphic Python `Symbol` objects equipped with overloaded algebraic operators and **Design by Contract (`@contract`)** pre/post-condition validators (with neural execution relying on external LLM APIs or local `symserver` `llama.cpp` / `vLLM` backends).

---

## Architectural Mechanics

`SymbolicAI` structures neuro-symbolic computation as a composable graph of `Expression` nodes dispatched across pluggable neural and formal engines:

1. **Dual-Mode `Symbol` Primitives (`.syn` vs. `.sem`):** Every `Symbol` wraps a native Python value that defaults to deterministic **syntactic mode** (standard Python string, numeric, bitwise, and list operations) and projects into **semantic mode** (`.sem`) only when LLM interpretation is explicitly requested via overloaded operators (`+`, `-`, `&`, `|`, `==`, `~`, `>>`).
2. **Design by Contract (`@contract`) & Type Validation:** Inspired by Bertrand Meyer's Design by Contract and integrated with Pydantic `LLMDataModel` types, `@contract(pre_remedy=..., post_remedy=...)` wraps `Expression.forward()` (the core execution method, alongside a `@property def prompt(self) -> str` on `@contract` classes). It validates deterministic `pre()` and `post()` predicates around execution and runs bounded self-correction remedies using runtime validation tracebacks before returning the `forward()` output.
3. **Multi-Engine Dispatch & `VERTEX` Evaluation:** LLM backends under `symai/backend/engines/neurosymbolic/<provider>/` (e.g., `OpenAIEngine`, `AnthropicEngine`, `LlamaCppEngine`, `VLLMEngine`, or local `symserver`) coexist with formal and retrieval tools invoked via `Interface('wolframalpha')` or Python execution and configured in `symai.config.json` (`WOLFRAMALPHA_API_KEY`, `SEARCH_ENGINE_*`, `OCR_ENGINE_*`), evaluated across multi-step computational graphs via the authors' **Vector Embedding for Relational Trajectory Evaluation through Cross-similarity (`VERTEX`)** score.

![SymbolicAI Python Symbol operator and @contract architecture compared with a declarative neuro-symbolic runtime](../images/symbolicai-symai-architecture.png)

---

## Reference Implementation Pattern (`symai` `@contract` + `LLMDataModel`)

```python
from pydantic import Field
from symai import Expression, Symbol
from symai.models import LLMDataModel
from symai.strategy import contract

class RiskTicket(LLMDataModel):
    counterparty: str = Field(description="Legal entity name")
    exposure_eur: float = Field(ge=0.0, description="Net exposure in EUR")
    tier: str = Field(description="Must be LOW, MEDIUM, or HIGH")

@contract(pre_remedy=False, post_remedy=True, accumulate_errors=True, verbose=False)
class ExposureClassifier(Expression):
    @property
    def prompt(self) -> str:
        return "Classify the counterparty exposure memo into LOW, MEDIUM, or HIGH tier."

    def pre(self, input: Symbol) -> bool:
        if len(str(input).strip()) < 10:
            raise ValueError("Input memo must contain a substantive counterparty statement.")
        return True

    def post(self, output: RiskTicket) -> bool:
        expected = "HIGH" if output.exposure_eur >= 1_000_000 else "LOW"
        if output.tier == "LOW" and expected == "HIGH":
            raise ValueError(f"Exposure {output.exposure_eur} EUR violates LOW tier ceiling (1M EUR).")
        return True

    def forward(self, input: Symbol, **kwargs) -> RiskTicket:
        # Core execution method wrapped by @contract validation and remedy retries
        return RiskTicket(counterparty="UNVERIFIED", exposure_eur=0.0, tier="HIGH")
```

---

## Multi-Axis Architecture Scorecard

| Evaluation Axis | SymbolicAI (`ExtensityAI/symbolicai`) | Constrained Decoding Only (`Outlines` / `Pydantic`) |
| :--- | :--- | :--- |
| **Kautz Taxonomy Type (1–6)** | **Type 3 (`Neuro \| Symbolic`)** — LLM semantic operators wrapped in `@contract` pre/post validation & Wolfram/Python interfaces | **Type 1 / Type 3** — FSM/CFG token-masking enforcing syntactic JSON grammar without semantic post-checks |
| **Time / Compute Complexity** | $O((1 + K_{\text{remedy}}) \cdot C_{\text{LLM}})$ where $K_{\text{remedy}}$ is retry count on `post()` contract violations | $O(1 \cdot C_{\text{LLM}})$ single-pass logit masking with DFA state lookup |
| **Retraining / Weight-Update Cost** | **Zero-retrain**; contracts, `Symbol` operators, and `LLMDataModel` schemas are pure Python code | **Zero-retrain**; compiles JSON Schema / regex into token-level finite-state automata |
| **CPU / GPU Hardware Footprint** | Lightweight Python SDK (`< 200 MB`) + external LLM backend (cloud API, GPU `vLLM`, or local CPU `symserver` / `llama.cpp`) | Lightweight Python library + local or remote LLM backend |
| **Typical Inference Latency** | `0.4–2.5 s` on nominal pass; scales linearly (`2×–5×`) when `@contract` triggers accumulative LLM remediation retries | `0.3–1.5 s` single generation pass (zero semantic retry overhead, zero semantic proof) |
| **Production Fit & Trade-offs** | Expressive code-first Python SDK for ML researchers composing neural operators with Python/Wolfram checks; compact local models (`< 8B`) can burn tokens in `@contract` retry loops if schemas are not pre-adapted | Guarantees valid JSON parseability, but passes semantically contradictory numbers unchallenged |

---

## Engineering Trade-Offs & Limitations

* **Post-Hoc Remedy Loops vs. Upfront Precondition Pruning:** `@contract(post_remedy=True)` feeds Python exception tracebacks back into the LLM context window to request a corrected structured object. With frontier models this converges quickly, whereas compact `1B–8B` CPU models often oscillate across multi-constraint violations unless tool schemas and candidate spaces are pruned *before* decoding.
* **Operator Overloading Debugging Surface:** Overloading Python operators (`sym_a & sym_b`, `~sym_a`) provides concise research ergonomics, but teams operating large production codebases must strictly track `.syn` vs. `.sem` mode boundaries so deterministic string checks do not accidentally trigger hidden LLM network calls.

## Primary References

* Marius-Constantin Dinu, Claudiu Leoveanu-Condrei, Markus Holzleitner, Werner Zellinger, Sepp Hochreiter, *"SymbolicAI: A framework for logic-based approaches combining generative models and solvers"*, CoLLAs 2024: https://arxiv.org/abs/2402.00854
* ExtensityAI — `symbolicai` (`symai`) Official GitHub Repository: https://github.com/ExtensityAI/symbolicai
