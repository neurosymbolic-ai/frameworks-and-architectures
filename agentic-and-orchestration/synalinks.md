# Synalinks: Keras-Style Typed Neuro-Symbolic DAGs and Evolutionary Prompt Optimization

[← `Frameworks & Architectures` Master List](../README.md) · [📊 Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Untyped prompt chains degrade rapidly as multi-step agent graphs grow: intermediate string parsing breaks silently, conditional branches leak malformed state, and fine-tuning weights for discrete workflow metrics is impractical. **[Synalinks](https://github.com/SynaLinks/synalinks)** (`Apache-2.0`, created by Yoan Sallami under the supervision of [Keras](https://github.com/keras-team/keras) author François Chollet; [documentation](https://synalinks.github.io/synalinks/)) is primarily a Keras 3-style LLM DAG orchestration and evolutionary prompt-optimization SDK—combining JSON-schema constrained decoding (`DataModel`), symbolic DAG combinators (`Branch`, `&`, `|`, `^`, `~`), embedded `KnowledgeBase` storage (`DuckDB`, `LanceDB`, `Ladybug`, `Relate`), and gradient-free genetic prompt optimization (`OMEGA`), while formal Datalog-to-SQL reasoning requires pairing with the separate [`SynaLinks/synalog`](https://github.com/SynaLinks/synalog) repository.

---

## Architectural Mechanics

`Synalinks` compiles declarative Python `Program` graphs into inspectable directed acyclic computation graphs:

1. **Constrained Structured `DataModel` Edges:** Every `Input`, `Generator`, `Action`, and `Decision` node consumes and emits strongly typed `synalinks.DataModel` schemas (Pydantic-compatible). Backends accessed via LiteLLM or Ollama apply grammar-constrained structured outputs so inter-node edges never fail JSON deserialization.
2. **Symbolic Control-Flow Algebra (`&`, `|`, `Branch`):** Instead of imperative `if/else` spaghetti, DAG branches compose via logical operators over `DataModel` states:
   * **Logical `And` (`x & y`):** Concatenates two `DataModel` schemas safely, short-circuiting to `None` if either upstream branch yielded `None` (inactive path).
   * **Logical `Or` (`x | y`):** Merges mutually exclusive `Branch` outputs cleanly without null-pointer boilerplate.
   * **`^` (Exclusive-Or) & `~` (Inversion):** Expresses guard paths when an upstream branch abstains.
3. **`OMEGA` Evolutionary In-Context Optimization:** Calling `program.compile(reward=..., optimizer="omega")` (or configuring via `synalinks.optimizers`) and `program.fit(...)` optimizes prompt instructions and few-shot demonstrations across the entire DAG using LLM-driven mutation, crossover, and Pareto selection—updating discrete prompt state rather than floating-point weights.
4. **Embedded `KnowledgeBase` & Separate `synalog` Pairing:** `Synalinks`'s embedded `KnowledgeBase` persists extracted `Entity` and `Relation` objects into `DuckDB`, `LanceDB`, `Ladybug`, or `Relate` (there is no native `Neo4j` or `Memgraph` backend in `SynaLinks/synalinks`). For formal Datalog-to-SQL compilation, teams can pair it separately with [`SynaLinks/synalog`](https://github.com/SynaLinks/synalog) (a separate Rust+PyO3 fork of Logica, not bundled inside `SynaLinks/synalinks`).

![Synalinks Keras-style typed Python DAG and OMEGA optimizer compared with a declarative runtime workspace](../images/synalinks-keras-dag.png)

---

## Reference Implementation Pattern (`Synalinks` Functional DAG)

```python
import asyncio
import synalinks

class Query(synalinks.DataModel):
    question: str = synalinks.Field(description="User technical or financial query")

class SQLPlan(synalinks.DataModel):
    rationale: str = synalinks.Field(description="Step-by-step relational join plan")
    readonly_sql: str = synalinks.Field(description="Parameterized SELECT statement")

class DirectReply(synalinks.DataModel):
    explanation: str = synalinks.Field(description="Direct conceptual answer without SQL")

async def build_routed_program(lm: synalinks.LanguageModel) -> synalinks.Program:
    inputs = synalinks.Input(data_model=Query)
    # Symbolic Branch routes execution across mutually exclusive typed subgraphs
    sql_branch, doc_branch = await synalinks.Branch(
        question="Does answering this query require aggregating relational SQL tables?",
        labels=["needs_sql", "conceptual_only"],
        branches=[
            synalinks.Generator(data_model=SQLPlan, language_model=lm),
            synalinks.Generator(data_model=DirectReply, language_model=lm),
        ],
        language_model=lm,
    )(inputs)
    # Logical OR (|) merges active branch output while discarding inactive None branch
    outputs = sql_branch | doc_branch
    return synalinks.Program(inputs=inputs, outputs=outputs, name="routed_analyst_dag")
```

---

## Multi-Axis Architecture Scorecard

| Evaluation Axis | Synalinks (`SynaLinks/synalinks`) | Imperative Prompt Chains (`LangGraph` / Raw SDK) |
| :--- | :--- | :--- |
| **Kautz Taxonomy Type (1–6)** | **Type 1 / Type 3 (`LLM DAG + Symbolic Combinators`)** — grammar-constrained neural `Generator` nodes wired via symbolic `Branch`/`&`/`\|` DAG algebra & embedded `KnowledgeBase` (or `Type 3` when paired externally with `synalog`/validators) | **Type 1 (`Neural`)** — untyped state dicts routed via Python callbacks |
| **Time / Compute Complexity** | $O(\|V_{\text{active}}\| \cdot C_{\text{LLM}})$ at inference along active DAG path; $O(G \cdot P \cdot N_{\text{train}} \cdot C_{\text{LLM}})$ offline during `OMEGA` `.fit()` | $O(S \cdot C_{\text{LLM}})$ across $S$ sequential graph steps; unbounded if cyclic agent loops lack guards |
| **Retraining / Weight-Update Cost** | **Zero weight fine-tuning**; `OMEGA` evolutionary `.fit()` consumes $10^2\text{–}10^4$ LLM calls offline to evolve prompt state | Manual prompt engineering per node |
| **CPU / GPU Hardware Footprint** | Lightweight Python SDK + external `LiteLLM`/Ollama provider + embedded `KnowledgeBase` (`DuckDB`, `LanceDB`, `Ladybug`, `Relate`) | Python runtime + external LLM API/server |
| **Typical Inference Latency** | `0.5–3.0 s` across a 2–3 hop typed `Program` DAG (depends on LiteLLM/Ollama backend) | `0.5–5.0+ s` with higher retry overhead on schema parse errors |
| **Production Fit & Trade-offs** | Clean, well-typed Keras-style Python SDK for ML teams building typed DAGs with embedded `KnowledgeBase` storage and evolving prompts via `OMEGA`; syntactic JSON validity still requires downstream semantic fact checks | Flexible for arbitrary Python glue, but prone to silent schema drift across edges |

---

## Engineering Trade-Offs & Limitations

* **Syntactic Schema Conformance vs. Semantic Invariants:** Constrained decoding guarantees that `SQLPlan` or a financial `DataModel` conforms to its JSON Schema, yet an LLM can still emit a syntactically valid number or tool parameter that violates an accounting identity or domain ontology—requiring deterministic runtime semantic gates downstream.
* **Embedded `KnowledgeBase` Synchronization Cost:** Materializing extracted entities into an embedded `KnowledgeBase` (`DuckDB`, `LanceDB`, `Ladybug`, `Relate`) works well for semi-static knowledge discovery, whereas high-frequency transactional ERP/SQL workloads benefit from querying live relational tables directly without maintaining a duplicate extracted store.

## Primary References

* Yoan Sallami — **Synalinks: Neuro-Symbolic LM Framework with Keras-like API** (Apache 2.0): https://github.com/SynaLinks/synalinks
* Synalinks Official Architecture & `OMEGA` Optimizer Documentation: https://synalinks.github.io/synalinks/
* Keras 3 Multi-Backend Deep Learning Framework: https://github.com/keras-team/keras
