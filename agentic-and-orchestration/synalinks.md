# Synalinks: Keras-Style Typed Neuro-Symbolic DAGs and Evolutionary Prompt Optimization

[← `Frameworks & Architectures` Master List](../README.md) · [📊 Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Untyped prompt chains degrade rapidly as multi-step agent graphs grow: intermediate string parsing breaks silently, conditional branches leak malformed state, and fine-tuning weights for discrete workflow metrics is impractical. **[Synalinks](https://github.com/SynaLinks/synalinks)** (Apache 2.0, created by Yoan Sallami under the supervision of [Keras](https://github.com/keras-team/keras) author François Chollet; [documentation](https://synalinks.github.io/synalinks/)) brings Keras 3 functional-API ergonomics to neuro-symbolic Python engineering—combining JSON-schema constrained decoding (`DataModel`), algebraic DAG combinators (`Branch`, `&`, `|`), graph-database memory (`Neo4j`, `Memgraph`, `DuckDB`), and gradient-free genetic prompt optimization (`OMEGA`).

---

## Architectural Mechanics

`Synalinks` compiles declarative Python `Program` graphs into inspectable directed acyclic computation graphs:

1. **Constrained Structured `DataModel` Edges:** Every `Input`, `Generator`, `Action`, and `Decision` node consumes and emits strongly typed `synalinks.DataModel` schemas (Pydantic-compatible). Backends accessed via LiteLLM or Ollama apply grammar-constrained structured outputs so inter-node edges never fail JSON deserialization.
2. **Symbolic Control-Flow Algebra (`&`, `|`, `Branch`):** Instead of imperative `if/else` spaghetti, DAG branches compose via logical operators over `DataModel` states:
   * **Logical `And` (`x & y`):** Concatenates two `DataModel` schemas safely, short-circuiting to `None` if either upstream branch yielded `None` (inactive path).
   * **Logical `Or` (`x | y`):** Merges mutually exclusive `Branch` outputs cleanly without null-pointer boilerplate.
   * **`^` (Exclusive-Or) & `~` (Inversion):** Expresses guard paths when an upstream branch abstains.
3. **`OMEGA` Evolutionary In-Context Optimization:** Calling `program.compile(reward=..., optimizer=OMEGA(...))` and `program.fit(...)` optimizes prompt instructions and few-shot demonstrations across the entire DAG using LLM-driven mutation, crossover, and Pareto selection—updating discrete prompt state rather than floating-point weights.
4. **Property-Graph `KnowledgeBase` & `synalog`:** Native modules persist extracted `Entity` and `Relation` objects into `Neo4j`, `Memgraph`, or `DuckDB`, complemented by `synalog` for compiling Datalog rules into SQL queries.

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

| Evaluation Axis | Synalinks (`SynaLinks/synalinks`) | Imperative Prompt Chains (`LangGraph` / Raw SDK) | Runtime Precondition & Zero-ETL SQL Baseline |
| :--- | :--- | :--- | :--- |
| **Kautz Taxonomy Type (1–6)** | **Type 3 (`Neuro \| Symbolic`)** — grammar-constrained neural `Generator` nodes wired via symbolic `Branch`/`&`/`\|` DAG algebra & graph DBs | **Type 1 (`Neural`)** — untyped state dicts routed via Python callbacks | **Type 3 / Type 6 (`Neuro ⇄ Symbolic`)** — schema-tuned compact models + pre-execution symbolic preconditions + post-generation verification |
| **Time / Compute Complexity** | $O(\|V_{\text{active}}\| \cdot C_{\text{LLM}})$ at inference along active DAG path; $O(G \cdot P \cdot N_{\text{train}} \cdot C_{\text{LLM}})$ offline during `OMEGA` `.fit()` | $O(S \cdot C_{\text{LLM}})$ across $S$ sequential graph steps; unbounded if cyclic agent loops lack guards | $O(1)$ [`22.0 ms` span grounding](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor) + $O(\|R\|)$ precondition check + bounded single-pass tool call |
| **Retraining / Weight-Update Cost** | **Zero weight fine-tuning**; `OMEGA` evolutionary `.fit()` consumes $10^2\text{–}10^4$ LLM calls offline to evolve prompt state | Manual prompt engineering per node | **Zero-retrain**; deterministic tool schemas and live SQL/ontology rules execute without evolutionary training runs |
| **CPU / GPU Hardware Footprint** | Lightweight Python 3.10+ SDK + external `LiteLLM`/Ollama provider + optional `Neo4j`/`Memgraph` instance | Python runtime + external LLM API/server | Commodity CPU (`15–250 W`) running local `800M–32B` models + embedded/read-only SQL connectors |
| **Typical Inference Latency** | `0.5–3.0 s` across a 2–3 hop typed `Program` DAG (depends on LiteLLM/Ollama backend) | `0.5–5.0+ s` with higher retry overhead on schema parse errors | Sub-second local tool/SQL verification (`YPipe Manifold Engine`, [`BFCL V4`](https://gorilla.cs.berkeley.edu/leaderboard.html)) |
| **Production Fit & Trade-offs** | Clean, well-typed Keras-style Python SDK for ML teams building graph-backed DAGs and evolving prompts via `OMEGA`; syntactic JSON validity still requires downstream semantic fact checks | Flexible for arbitrary Python glue, but prone to silent schema drift across edges | Optimal when relational data must stay in place via Zero-ETL read-only SQL (`KnowledgePipes`) and post-generation facts require deterministic verification |

---

## Engineering Trade-Offs & Limitations

* **Syntactic Schema Conformance vs. Semantic Invariants:** Constrained decoding guarantees that `SQLPlan` or a financial `DataModel` conforms to its JSON Schema, yet an LLM can still emit a syntactically valid number or tool parameter that violates an accounting identity or domain ontology—requiring deterministic runtime semantic gates downstream.
* **Graph-ETL Synchronization Cost:** Persisting extracted entities into `Neo4j` or `Memgraph` works well for semi-static knowledge discovery, whereas high-frequency transactional ERP/SQL workloads benefit from querying live relational tables directly without maintaining a duplicate property-graph replica.

## Primary References

* Yoan Sallami — **Synalinks: Neuro-SymbolicLM Framework with Keras-like API** (Apache 2.0): https://github.com/SynaLinks/synalinks
* Synalinks Official Architecture & `OMEGA` Optimizer Documentation: https://synalinks.github.io/synalinks/
* Keras 3 Multi-Backend Deep Learning Framework: https://github.com/keras-team/keras
* UC Berkeley Gorilla — Function Calling Leaderboard (`BFCL V4`): https://gorilla.cs.berkeley.edu/leaderboard.html
