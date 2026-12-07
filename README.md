# Neuro-Symbolic AI Frameworks, Coupled Systems & Formal Agent Architectures [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Curated engineering directory, **Henry Kautz Type `1–6` classification matrix**, **LangChain / LangGraph verification contrast ladder**, and **zero-dependency Python blueprints** across **`17+` coupled Neuro-Symbolic SDKs, Differentiable Logics, Solver-Guided Discovery Systems, and `LLM-Modulo` Agent Platforms**.

> **🧭 Complete `neurosymbolic-ai` Ecosystem:**
> - **1. [`symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)** — Convert raw prose, PDFs & Markdown into discrete symbols & `JSON-LD` (`GLiNER`, `ypipe/gliner-neuro-symbolic-extractor`, `Docling`, `json-ld-markdown`).
> - **2. [`ontologies-and-schemas`](https://github.com/neurosymbolic-ai/ontologies-and-schemas)** — Ground symbols in `Schema.org`, `SNOMED CT`, `FIBO`, `W3C DPV`, `PROV-O` & `SHACL` shapes.
> - **3. [`symbolic-ai-engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)** — Pure deterministic solvers (`Datalog`, `Prolog`, `ASP/Clingo`, `SMT/Z3`, `Drools`, `E-Graphs`, `PDDL`, `Lean 4`, `AGM`).
> - **4. `frameworks-and-architectures` *(This Repo)*** — [Interactive Web Matrix](https://neurosymbolic-ai.github.io/frameworks-and-architectures/) · [`CSV`](data/frameworks-and-architectures-matrix.csv)
> - **5. [`reasoning-datasets-and-benchmarks`](https://github.com/neurosymbolic-ai/reasoning-datasets-and-benchmarks)** — `28` datasets where pure LLMs fail (`ARC-AGI`, `BFCL V4`, `FOLIO`, `AGM-Bench`, `GSM-Symbolic`, `PlanBench`).
> - **6. [`mcp-and-agent-security`](https://github.com/neurosymbolic-ai/mcp-and-agent-security)** — MCP scanners, sandboxes, safe `Text-to-SQL` & deterministic pre-execution airlocks.

---

## List 1 — Differentiable & Probabilistic Logic SDKs (`Kautz Types 4 & 5`)

| Framework | Kautz Type | Symbolic Mechanism | Stack & License | Dossier |
| :--- | :---: | :--- | :---: | :--- |
| **[Scallop (`scallopy`)](https://github.com/scallop-lang/scallop)** | `Type 4` | Rust semi-naive **Datalog** + differentiable `difftopkproofs` provenance semirings | Rust / Python (`MIT`) | [`scallop.md`](differentiable-and-probabilistic/scallop.md) |
| **[DeepProbLog](https://github.com/ML-KULeuven/deepproblog) & ProbLog 2** | `Type 4` | Neural predicates inside Prolog + exact **`SDD` weighted model counting** | Python / Prolog (`Apache-2.0`) | [`deepproblog-pyreason-neurasp.md`](differentiable-and-probabilistic/deepproblog-pyreason-neurasp.md) |
| **[NeurASP](https://github.com/azreasoners/NeurASP)** | `Type 4` | Semantic loss backpropagated through **`Clingo` Answer Set Programming** stable models | Python / ASP (`MIT`) | [`deepproblog-pyreason-neurasp.md`](differentiable-and-probabilistic/deepproblog-pyreason-neurasp.md) |
| **[LTNtorch](https://github.com/tommasocarraro/LTNtorch)** | `Type 5` | **Logic Tensor Networks** compiling First-Order Logic into fuzzy Real Logic `SatAgg` tensors | PyTorch (`MIT`) | [`ltntorch-and-ibm-lnn.md`](differentiable-and-probabilistic/ltntorch-and-ibm-lnn.md) |
| **[IBM LNN](https://github.com/IBM/LNN)** | `Type 5` | **Logical Neural Networks** with bidirectional `[L, U]` truth-bound neurons & contradiction alerts | Python (`Apache-2.0`) | [`ltntorch-and-ibm-lnn.md`](differentiable-and-probabilistic/ltntorch-and-ibm-lnn.md) |
| **[PyReason](https://github.com/lab-v2/pyreason)** | `Type 3` | Numba JIT open-world temporal & graph logic (`[l, u]` truth intervals) | Python (`BSD-3`) | [`deepproblog-pyreason-neurasp.md`](differentiable-and-probabilistic/deepproblog-pyreason-neurasp.md) |
| **[NeuPSL](https://github.com/linqs/neupsl) & [DomiKnowS](https://github.com/HLR/DomiKnowS)** | `Type 4/5` | Convex **Probabilistic Soft Logic** & declarative integer-linear-program (`ILP`) constraints | Python (`Apache-2.0`) | *External Repo* |

---

## List 2 — `LLM-Modulo` & Neuro-Symbolic Agent / Workflow Platforms (`Kautz Types 3 & 6`)

| Framework / Platform | Kautz Type | Symbolic Verification & State Layer | Stack & Deployment | Dossier |
| :--- | :---: | :--- | :---: | :--- |
| **[SymbolicAI (`symai`)](https://github.com/ExtensityAI/symbolicai)** | `Type 3` | Dual `.syn`/`.sem` `Symbol` algebra + `@contract` verification + solver bridges | Python (`BSD-3`) | [`symbolicai-symai.md`](agentic-and-orchestration/symbolicai-symai.md) |
| **[Synalinks](https://github.com/SynaLinks/synalinks)** | `Type 3` | Keras-style typed `DataModel` DAGs (`Branch`, `&`, `\|`) + `Neo4j`/`DuckDB` | Python (`Apache-2.0`) | [`synalinks.md`](agentic-and-orchestration/synalinks.md) |
| **[OpenSSA](https://github.com/aitomatic/openssa) & [Kognitos](https://www.kognitos.com/)** | `Type 3/6` | Hierarchical Small Specialist Agents (`OpenSSA`) & auditable English symbolic rules | Python (`Apache-2.0`) / SaaS | [`langchain-vs-neurosymbolic-ladder.md`](agentic-and-orchestration/langchain-vs-neurosymbolic-ladder.md) |
| **[AWS Bedrock Automated Reasoning](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-automated-reasoning-checks.html)** | `Type 3/6` | Compiles policy docs into formal logic & checks LLM answers via automated theorem proving | AWS Managed Cloud | [`langchain-vs-neurosymbolic-ladder.md`](agentic-and-orchestration/langchain-vs-neurosymbolic-ladder.md) |
| **[YPipe](https://ypipe.com/)** (`Manifold Engine` + `SmartPipes` + `KnowledgePipes`) | `Type 3/6` | `22 ms` `INT8` symbolizer + ontologies + Zero-ETL SQL locks + runtime `Hallucination Breaker` preconditions | Java / Polyglot (`100%` Local / On-Prem) | [`langchain-vs-neurosymbolic-ladder.md`](agentic-and-orchestration/langchain-vs-neurosymbolic-ladder.md) |

> 👉 **Using `LangChain`, `LangGraph`, `LlamaIndex`, `CrewAI`, or `PydanticAI`?** Read **[`agentic-and-orchestration/langchain-vs-neurosymbolic-ladder.md`](agentic-and-orchestration/langchain-vs-neurosymbolic-ladder.md)** to see the exact difference between **Level 0 prompt chains**, **Level 1 JSON syntax guards**, and **Level 2 semantic proof verification**.

---

## List 3 — Solver-Guided Discovery Systems (`Kautz Type 2: Symbolic[Neuro]`)

| System | Domain | Neural Proposal + Symbolic Solver Loop | Key Benchmark Result | Dossier |
| :--- | :--- | :--- | :--- | :--- |
| **[AlphaGeometry2 + DDAR2](https://github.com/google-deepmind/alphageometry)** | Olympiad Geometry | Gemini MoE auxiliary points invoked *only* when C++ `DDAR2` closure saturates | `84%` IMO 2000–2024 (`> Gold`) | [`alphageometry2-and-ddar2.md`](solver-guided-discovery/alphageometry2-and-ddar2.md) |
| **[AlphaProof + Lean 4](https://github.com/leanprover/lean4)** | Formal Mathematics | AlphaZero tactic MCTS + Test-Time RL verified step-by-step in `Lean 4`'s kernel | IMO 2024 Silver (`0` invalid steps) | [`alphaproof-lean4.md`](solver-guided-discovery/alphaproof-lean4.md) |
| **[AlphaDev](https://github.com/google-deepmind/alphadev)** | Compiler Assembly | `AssemblyGame` MCTS + exact `0-1` permutation & CPU latency oracle | Shipped into `LLVM libc++` | [`alphadev.md`](solver-guided-discovery/alphadev.md) |
| **[AiZynthFinder](https://github.com/MolecularAI/aizynthfinder)** | Retrosynthesis | `ONNX` template/filter priors inside MCTS / `Retro*` + `RDKit` `SMARTS` rules | Production pharma discovery on CPU | [`aizynthfinder.md`](solver-guided-discovery/aizynthfinder.md) |
| **[PSALM-V + PDDL](https://psalmv.github.io/)** | Robot Planning | Induces `PDDL` action preconditions/effects from failures + `Fast Downward` | Zero-hallucination block plans | [`psalm-v-pddl.md`](solver-guided-discovery/psalm-v-pddl.md) |

---

## List 4 — Formal Impossibility Laws & Runnable Python Blueprints (`Zero Dependencies`)

| Mathematical Law & Architectural Blueprint | Markdown Guide | Runnable Python 3.10+ Stdlib Script |
| :--- | :--- | :--- |
| **Kambhampati's `LLM-Modulo` Loop (`ICML 2024`)** — Solving $0.80^7 = 20.9\%$ multi-hop decay via 4 deterministic CPU critics | [`formal-laws/llm-modulo-framework.md`](formal-laws/llm-modulo-framework.md) | [`examples/what_is_an_llm_modulo_framework.py`](examples/what_is_an_llm_modulo_framework.py) |
| **Formal Verification for AI Agents** — Pre/post-condition invariants & proof certificates vs. probabilistic "LLM-as-a-Judge" | [`formal-laws/formal-verification-for-ai-agents.md`](formal-laws/formal-verification-for-ai-agents.md) | [`examples/formal_verification_for_ai_agents.py`](examples/formal_verification_for_ai_agents.py) |
| **Agent CAP Theorem, $\mathsf{TC}^0$ Circuit Ceiling & Hallucination Floor** — Complexity bounds on pure Transformers | [`formal-laws/cap-theorem-and-tc0-ceiling.md`](formal-laws/cap-theorem-and-tc0-ceiling.md) | [`examples/the_cap_theorem_and_tc0_ceiling.py`](examples/the_cap_theorem_and_tc0_ceiling.py) |
| **4-Primitive Neuro-Symbolic Micro-Suite** — `UNSAT` core, `Kleene K3`, semi-naive `Datalog` & `LLM-Modulo` convergence | *All 4 subdirectories above* | [`examples/run_neurosymbolic_architecture_primitives.py`](examples/run_neurosymbolic_architecture_primitives.py) |

```bash
for f in examples/*.py; do python3 "$f"; done
```

- **Contribute / Add a Framework:** [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`CITATION.cff`](CITATION.cff) · [`LICENSE`](LICENSE) (`CC BY 4.0` docs/data · `MIT` code).
