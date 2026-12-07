# DSPy (`stanfordnlp/dspy`): Declarative LM Programming, Teleprompter Compilation & Symbolic Assertion Backtracking

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[DSPy](https://github.com/stanfordnlp/dspy)** (`MIT`, Stanford NLP — Khattab et al., *ICLR* 2024) replaces fragile manual string prompt templates with **declarative Python `Signature` contracts**, composable `dspy.Module` pipelines, and automated prompt/weight optimizers (`MIPROv2`, `BootstrapFewShot`). While `DSPy` alone is a **Level 1 declarative neural compiler**, pairing `dspy.Refine` / reward functions (evolving `dspy.Assert` & `dspy.Suggest`) with **external deterministic solvers (`Z3`, `SQL` ASTs, `Lean 4`, `SHACL`)** upgrades it cleanly into a **Kautz Type 3 (`LLM-Modulo`)** closed-loop verifier.

---

## 1. Architectural Mechanics

1. **Typed `dspy.Signature` Contracts (`inputs -> outputs`):** Separates *what* transformation a step performs (`question, schema -> sql_query`) from *how* a specific model is prompted or fine-tuned.
2. **Metric-Driven Compilation (`MIPROv2` / `BootstrapFinetune`):** Automatically searches instruction candidates and few-shot demonstrations against an objective evaluation metric—allowing a **deterministic symbolic verifier** (`0` or `1` exact proof score) to serve directly as the compilation oracle, including distilling `70B` teacher traces into `0.8B–8B` student models!
3. **Closed-Loop Symbolic Refinement (`dspy.Refine` / Assertion Backtracking):** Executes a deterministic Python/solver check on candidate outputs and feeds exact failure diagnostics back into bounded retry turns.

---

## 2. Python Blueprint (`DSPy` + Deterministic Symbolic Critic Metric)

```python
import dspy

class TextToSafeSql(dspy.Signature):
    \"\"\"Translate question into a read-only tenant-scoped SELECT query with an explicit LIMIT.\"\"\"
    question: str = dspy.InputField()
    tenant_id: str = dspy.InputField()
    sql_query: str = dspy.OutputField()

def deterministic_sql_critic_reward(args: dict, pred: dspy.Prediction) -> float:
    sql = pred.sql_query.strip().rstrip(";")
    if ";" in sql or not sql.upper().startswith("SELECT "):
        return 0.0
    if f"tenant_id = '{args['tenant_id']}'" not in sql or "LIMIT " not in sql.upper():
        return 0.0
    return 1.0  # Certified read-only + tenant-scoped + bounded!

verified_sql_module = dspy.Refine(
    module=dspy.ChainOfThought(TextToSafeSql),
    N=3,
    reward_fn=deterministic_sql_critic_reward,
    threshold=1.0,
)
```

---

## 3. Complexity & Production Trade-Offs

| Axis | Technical Assessment |
| :--- | :--- |
| **Kautz Taxonomy Role** | **Level 1 Declarative Neural Compiler $\\rightarrow$ `Type 3` (`LLM-Modulo`)** when `reward_fn` / `metric` invokes a sound symbolic solver |
| **Where It Excels** | Eliminating manual prompt engineering across model upgrades and distilling verified symbolic traces into compact local models |
| **Standalone Limitation** | Contains no built-in ontology reasoner, Datalog/SMT engine, or `AGM` truth-maintenance store—requires external symbolic critics |
| **References & Repo** | Khattab et al., *ICLR* 2024 ([`arXiv:2310.03714`](https://arxiv.org/abs/2310.03714)) · [`stanfordnlp/dspy`](https://github.com/stanfordnlp/dspy) (`MIT`) |
