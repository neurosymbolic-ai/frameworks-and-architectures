# DSPy (`stanfordnlp/dspy`): Declarative LM Programming, Teleprompter Compilation & Symbolic Assertion Backtracking

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[DSPy](https://github.com/stanfordnlp/dspy)** (`MIT`, Stanford NLP — Khattab et al., *ICLR* 2024) is a **general declarative LLM programming & optimization SDK** (**Level 1 declarative neural compiler** by default) that replaces manual string prompt templates with **declarative Python `Signature` contracts**, composable `dspy.Module` pipelines, and automated prompt/weight optimizers (`MIPROv2`, `BootstrapFewShot`, `BootstrapFinetune`). `DSPy` contains no built-in symbolic solver, ontology reasoner, or truth-maintenance store; it functions as a **Kautz Type 3 (`LLM-Modulo`)** closed-loop verifier only when paired externally with deterministic verifiers (`Z3`, `sqlglot` SQL AST parsers, `Lean 4`, `SHACL`) inside a `reward_fn` (via `dspy.Refine`, replacing the deprecated/removed `dspy.Assert` and `dspy.Suggest` APIs from pre-2.6 releases) or compilation metric.

---

## 1. Architectural Mechanics

1. **Typed `dspy.Signature` Contracts (`inputs -> outputs`):** Separates *what* transformation a step performs (`question, schema -> sql_query`) from *how* a specific model is prompted or fine-tuned.
2. **Metric-Driven Compilation (`MIPROv2` / `BootstrapFinetune`):** Automatically searches instruction candidates and few-shot demonstrations against an objective evaluation metric—allowing an **external deterministic symbolic verifier** (`0` or `1` exact proof score) to serve directly as the compilation oracle, including teacher-to-student distillation via `BootstrapFinetune` (e.g., distilling large teacher traces into compact student models).
3. **Closed-Loop Refinement (`dspy.Refine`):** Executes a `reward_fn(args, pred) -> float` on candidate outputs across bounded retry turns. Because `reward_fn` returns only a scalar `float` rather than an error string, `dspy.Refine` invokes an internal LM call to synthesize a qualitative `hint_` from the score and the `reward_fn` source code rather than forwarding raw `UNSAT` cores or solver diagnostic strings directly.

---

## 2. Python Blueprint (`DSPy` + Deterministic Symbolic Critic Metric)

```python
import dspy
import sqlglot
from sqlglot import exp

class TextToSafeSql(dspy.Signature):
    """Translate question into a read-only tenant-scoped SELECT query with an explicit LIMIT."""
    question: str = dspy.InputField()
    tenant_id: str = dspy.InputField()
    sql_query: str = dspy.OutputField()

def deterministic_sql_critic_reward(args: dict, pred: dspy.Prediction) -> float:
    # Note: naive string checks (startswith("SELECT "), ";" in sql, substring tenant checks)
    # are bypassable via OR 1=1 tautologies, CTEs, or SQL comments; parse the SQL AST with sqlglot.
    try:
        statements = sqlglot.parse(pred.sql_query)
    except sqlglot.errors.ParseError:
        return 0.0
    if len(statements) != 1 or not isinstance(statements[0], exp.Select):
        return 0.0
    select = statements[0]
    if select.args.get("limit") is None or select.args.get("where") is None:
        return 0.0
    # Additional AST traversal / bound-parameter checks are needed for strict tenant isolation.
    return 1.0 if args["tenant_id"] in select.args["where"].sql() else 0.0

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
| **Kautz Taxonomy Role** | **Level 1 Declarative Neural Compiler $\rightarrow$ `Type 3` (`LLM-Modulo`)** when `reward_fn` / `metric` invokes a sound symbolic solver |
| **Where It Excels** | Eliminating manual prompt engineering across model upgrades and distilling verified symbolic traces into compact local models |
| **Standalone Limitation** | Contains no built-in ontology reasoner, Datalog/SMT engine, or `AGM` truth-maintenance store—requires external symbolic critics |
| **References & Repo** | Khattab et al., *ICLR* 2024 ([`arXiv:2310.03714`](https://arxiv.org/abs/2310.03714)) · [`stanfordnlp/dspy`](https://github.com/stanfordnlp/dspy) (`MIT`) |
