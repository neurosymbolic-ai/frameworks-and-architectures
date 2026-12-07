# The 3-Level Agent Verification Ladder: Why `LangChain`, `LangGraph`, and `CrewAI` Are Not Neuro-Symbolic

[← `Frameworks & Architectures` Master List](../README.md) · [📊 Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

A frequent source of architectural confusion in enterprise AI is treating imperative prompt/graph wrappers (`LangChain`, `LangGraph`, `LlamaIndex`, `CrewAI`, `AutoGen`, `Spring AI`, `LangChain4j`, `PydanticAI`) as "neuro-symbolic". While useful for rapid prototyping and routing, imperative wrappers lack **formal logical semantics, deductive closure, `UNSAT` counterexample generation, and `AGM` truth maintenance**.

---

## Side-by-Side Comparison Across the 3 Stack Levels

| Level & Category | Representative Frameworks & SDKs | What Gets Checked Before Action | Mathematical Failure Mode |
| :--- | :--- | :--- | :--- |
| **Level 0 — Imperative Prompt & Multi-Agent Chains** | [`LangChain`](https://github.com/langchain-ai/langchain), [`LlamaIndex`](https://github.com/run-llama/llama_index), [`CrewAI`](https://github.com/crewAIInc/crewAI), [`AutoGen`](https://github.com/microsoft/autogen), [`Spring AI`](https://spring.io/projects/spring-ai), [`LangChain4j`](https://github.com/langchain4j/langchain4j) | Natural-language prompt templates, cosine vector RAG, and LLM-judging-LLM retry loops (`0` formal logic) | Compound multi-hop probability decay ($p^k$: $0.80^7 = 20.9\%$), unfaithful Chain-of-Thought, and silent constraint dropping |
| **Level 1 — Syntactic & State-Machine Guardrails** | [`LangGraph`](https://github.com/langchain-ai/langgraph), [`PydanticAI`](https://github.com/pydantic/pydantic-ai), [`DSPy`](https://github.com/stanfordnlp/dspy), [`Outlines`](https://github.com/dottxt-ai/outlines), [`NeMo Guardrails`](https://github.com/NVIDIA/NeMo-Guardrails) | Valid JSON / `CFG` syntax (`Pydantic` types) and imperative `if/else` state transitions | **Syntax $\neq$ Semantics:** emits `100%` valid JSON (`{"dose_mg": 5000, "egfr": 22}`) that violates clinical, financial, or SQL domain invariants |
| **Level 2 — Coupled Neuro-Symbolic Frameworks & Platforms** | [`Scallop`](../differentiable-and-probabilistic/scallop.md), [`DeepProbLog` / `PyReason`](../differentiable-and-probabilistic/deepproblog-pyreason-neurasp.md), [`LTNtorch` / `IBM LNN`](../differentiable-and-probabilistic/ltntorch-and-ibm-lnn.md), [`SymbolicAI`](symbolicai-symai.md), [`Synalinks`](synalinks.md), [`OpenSSA`](https://github.com/aitomatic/openssa), [`Kognitos`](https://www.kognitos.com/), [`AWS Automated Reasoning`](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-automated-reasoning-checks.html), [`YPipe`](https://ypipe.com/) | Formal deductive closure (`Datalog`, `SMT`/`Z3`, `ASP`/`Clingo`, `OWL`/`SHACL`, `Kleene K3`), minimal `UNSAT` counterexample feedback (`LLM-Modulo`), and `AGM` belief contraction | Requires explicit [Symbolizers](https://github.com/neurosymbolic-ai/symbolizers) + [Ontologies](https://github.com/neurosymbolic-ai/ontologies-and-schemas) + [Symbolic Engines](https://github.com/neurosymbolic-ai/symbolic-ai-engines) |

---

## Upgrading a Level 0 / Level 1 Stack to Level 2 (`LLM-Modulo` Pattern)

1. **Replace LLM JSON Extraction on Input** with a `22 ms` deterministic offset-slicing [Symbolizer](https://github.com/neurosymbolic-ai/symbolizers) (`GLiNER` / [`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor)).
2. **Validate Against Standard [Ontologies & `SHACL` Shapes](https://github.com/neurosymbolic-ai/ontologies-and-schemas)** (`Schema.org`, `SNOMED CT`, `FIBO`, `W3C DPV`, `PROV-O`).
3. **Gate Every Tool Call Through a Sound [Symbolic Critic](https://github.com/neurosymbolic-ai/symbolic-ai-engines)** (`Z3`, `Datalog`, `Clingo`, `Drools`, or `YPipe Manifold Engine` preconditions) returning exact counterexamples on violation (`python3 examples/what_is_an_llm_modulo_framework.py`).
