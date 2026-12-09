# Neuro-Symbolic AI Frameworks, Enterprise JVM Stacks & Formal Agent Architectures [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Curated engineering directory, **Henry Kautz Type `1–6` classification matrix**, **Python & Enterprise Java (`JVM`) verification ladder**, and **dedicated deep-dive Markdown dossiers (`1` framework = `1` standalone technical guide)** across **`26` Neuro-Symbolic SDKs, Coupled Enterprise JVM & LLM Stacks (`Spring AI`, `LangChain4j`, `Embabel` `GOAP`, `Timefold`, `Drools/DMN`, `Apache Jena/RDF4J`, `YPipe`), Differentiable Logics, Solver-Guided Discovery Systems, and Formal Agent Laws**.

> **🤖 Deep AI Research Synthesis — Pull Requests for Corrections & Additions Welcome!**
> This repository, its taxonomy mappings, and its technical dossiers were synthesized with **Deep AI Research** and cross-checked against primary repositories and papers. Because frameworks evolve rapidly—and some entries below are **pure symbolic engines** or **general LLM orchestration SDKs** included for their role as building blocks in hybrid architectures—**Pull Requests and Issues for factual corrections, API updates, clarifications, or new framework additions are warmly welcome** via [`CONTRIBUTING.md`](CONTRIBUTING.md)!

> **🧭 Complete `neurosymbolic-ai` Ecosystem:**
> - **1. [`symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)** — Convert raw prose, PDFs & tables into discrete symbols & `JSON-LD` (`GLiNER`, [`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor), `SapBERT`, `Docling`, `Outlines`).
> - **2. [`ontologies-and-schemas`](https://github.com/neurosymbolic-ai/ontologies-and-schemas)** — Ground symbols in `Schema.org`, `SNOMED CT`, `FIBO`, `W3C DPV`, `PROV-O`, `SHACL` & `NVIDIA Auto Ontology`.
> - **3. [`symbolic-ai-engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)** — Pure deterministic solvers (`Datalog`, `Prolog`, `ASP/Clingo`, `SMT/Z3`, `Drools`, `E-Graphs`, `PDDL`, `Lean 4`, `AGM`).
> - **4. `frameworks-and-architectures` *(This Repo)*** — [`26-Framework CSV`](data/frameworks-and-architectures-matrix.csv)
> - **5. [`reasoning-datasets-and-benchmarks`](https://github.com/neurosymbolic-ai/reasoning-datasets-and-benchmarks)** — Evaluation suites where pure LLMs fail (`ARC-AGI`, `BFCL V4`, `FOLIO`, `AGM-Bench`, `GSM-Symbolic`, `PlanBench`).
> - **6. [`mcp-and-agent-security`](https://github.com/neurosymbolic-ai/mcp-and-agent-security)** — MCP scanners, sandboxes, safe `Text-to-SQL` & deterministic pre-execution airlocks.

---

## List 1 — Enterprise Java & JVM Stacks (`jvm-and-enterprise-java/` — `7` Dedicated Dossiers)

Enterprise production backends run overwhelmingly on the **JVM (`Java 17/21+` & `Kotlin`)**. Note the distinction between **LLM orchestration SDKs** (`Spring AI`, `LangChain4j`), **pure symbolic engines** (`Timefold`, `Drools/DMN`, `Jena/RDF4J` — which contain no neural component of their own until coupled externally), and **natively coupled JVM neuro-symbolic frameworks/platforms** (`Embabel`, `YPipe`):

| JVM Framework / Platform | Native Role & Kautz Coupling | Symbolic Planning, Rule or Verification Core | License & Stack | Dedicated Dossier |
| :--- | :---: | :--- | :---: | :--- |
| **[Spring AI](https://github.com/spring-projects/spring-ai)** | `LLM SDK -> Type 3` | `CallAdvisor` (`1.0+`) / `ToolCallingAdvisor` (`2.0+`) interceptor rings + Java `MCP` SDK + external solver hooks | Java 17+ (`Apache-2.0`) | [`spring-ai.md`](jvm-and-enterprise-java/spring-ai.md) |
| **[LangChain4j](https://github.com/langchain4j/langchain4j) & [Quarkus LangChain4j](https://github.com/quarkiverse/quarkus-langchain4j)** | `LLM SDK -> Type 3` | Runtime `@AiService` / Quarkus build-time `@RegisterAiService` + **`OutputGuardrail` `reprompt` loop** | Java 17+ (`Apache-2.0`) | [`langchain4j-and-quarkus.md`](jvm-and-enterprise-java/langchain4j-and-quarkus.md) |
| **[Embabel (`embabel-agent`)](https://github.com/embabel/embabel-agent)** *(Rod Johnson)* | `Native Type 2 / Type 3` | Deterministic symbolic **`GOAP` (`STRIPS`/`A*`) action planner** over typed JVM domain models + `OODA` replanning | Kotlin / Java 21+ (`Apache-2.0`) | [`embabel-agent-goap.md`](jvm-and-enterprise-java/embabel-agent-goap.md) |
| **[Timefold Solver](https://github.com/TimefoldAI/timefold-solver)** | `Pure Symbolic -> Type 3` | Incremental `Bavet` `ConstraintStreams` (`HardSoftScore`) + metaheuristics enforcing hard scheduling/routing rules | Java 17/21+ (`Apache-2.0` CE / Commercial EE) | [`timefold-solver.md`](jvm-and-enterprise-java/timefold-solver.md) |
| **[Apache KIE (`Drools`, `Kogito` & `OMG DMN`)](https://github.com/apache/incubator-kie-drools)** | `Pure Symbolic -> Type 3` | `Phreak` production rules + **`insertLogical` JTMS truth maintenance** + auditable `OMG DMN` (`FEEL`) decision tables | Java 17+ (`Apache-2.0`) | [`apache-kie-drools-kogito-dmn.md`](jvm-and-enterprise-java/apache-kie-drools-kogito-dmn.md) |
| **[Apache Jena](https://github.com/apache/jena) & [Eclipse RDF4J](https://github.com/eclipse-rdf4j/rdf4j)** | `Pure Symbolic -> Type 3` | Open-world `RDFS`/`OWL` rule reasoners (`Jena`) + closed-world transactional **`ShaclSail` `JSON-LD`/`RDF` commit gate** (`RDF4J`) | Java 17+ (`Apache-2.0` / `EDL-1.0`) | [`apache-jena-and-rdf4j.md`](jvm-and-enterprise-java/apache-jena-and-rdf4j.md) |
| **[YPipe (`Manifold Engine` + `SmartPipes` + `KnowledgePipes`)](https://ypipe.com/)** | `Native Type 3 / Type 6` | Turnkey JVM + native platform: `INT8 ONNX` symbolizer + declarative ontologies + neuro-symbolic `Manifold Engine` (symbolic engine not publicly stated) + Zero-ETL SQL | Java / Polyglot (`Proprietary Preview` · `Apache-2.0` Weights) | [`ypipe-manifold-platform.md`](jvm-and-enterprise-java/ypipe-manifold-platform.md) |

---

## List 2 — Differentiable, Probabilistic & Graph Logic SDKs (`differentiable-and-probabilistic/` — `8` Dedicated Dossiers)

| Framework | Native Role & Kautz Type | Symbolic & Mathematical Mechanism | Stack & License | Dedicated Dossier |
| :--- | :---: | :--- | :---: | :--- |
| **[Scallop (`scallopy`)](https://github.com/scallop-lang/scallop)** | `Native Type 4` | Rust semi-naive **Datalog** + differentiable `difftopkproofs` / `diffminmaxprob` provenance semirings | Rust / Python (`MIT`) | [`scallop.md`](differentiable-and-probabilistic/scallop.md) |
| **[DeepProbLog](https://github.com/ML-KULeuven/deepproblog)** | `Native Type 4` | Neural predicates (`nn/4`) inside `ProbLog 2` + exact **`SDD` weighted model counting** | Python / Prolog (`Apache-2.0`) | [`deepproblog.md`](differentiable-and-probabilistic/deepproblog.md) |
| **[NeurASP](https://github.com/azreasoners/NeurASP)** | `Native Type 4` | Semantic gradients through **`Potassco Clingo` Answer Set Programming** stable models | Python / ASP (`Source-Available`) | [`neurasp.md`](differentiable-and-probabilistic/neurasp.md) |
| **[PyReason](https://github.com/lab-v2/pyreason)** | `Pure Symbolic -> Type 3` | Numba JIT generalized annotated **`[l, u]` temporal & graph logic** fixpoints with trace provenance | Python (`BSD-2-Clause`) | [`pyreason.md`](differentiable-and-probabilistic/pyreason.md) |
| **[LTNtorch](https://github.com/tommasocarraro/LTNtorch)** | `Native Type 5` | PyTorch **Logic Tensor Networks** compiling First-Order Logic into fuzzy Real Logic `SatAgg` tensors | PyTorch (`MIT`) | [`ltntorch.md`](differentiable-and-probabilistic/ltntorch.md) |
| **[IBM Logical Neural Networks (`LNN`)](https://github.com/IBM/LNN)** | `Native Type 5` | `1-to-1` syntax-isomorphic neurons with **omnidirectional `[L, U]` bounds** & contradiction alerts | Python (`Apache-2.0`) | [`ibm-lnn.md`](differentiable-and-probabilistic/ibm-lnn.md) |
| **[NeuPSL](https://github.com/linqs/neupsl-ijcai23)** | `Native Type 4 / 5` | **Neural Probabilistic Soft Logic** solving Łukasiewicz Hinge-Loss MRFs via convex `ADMM` `MAP` inference | Python / Java (`Apache-2.0`) | [`neupsl.md`](differentiable-and-probabilistic/neupsl.md) |
| **[DomiKnowS](https://github.com/HLR/DomiKnowS)** | `Native Type 3 / 4` | Declarative Python ontology constraints compiled to Primal-Dual loss + **`Gurobi` `ILP` test-time inference** | Python (`MIT`) | [`domiknows.md`](differentiable-and-probabilistic/domiknows.md) |

---

## List 3 — Python & Cloud Agentic / Verification Stacks (`agentic-and-orchestration/` — `7` Guides)

| Framework / Service | Native Role & Kautz Type | Symbolic Verification & State Layer | Stack & License | Dedicated Dossier |
| :--- | :---: | :--- | :---: | :--- |
| **[SymbolicAI (`symai`)](https://github.com/ExtensityAI/symbolicai)** | `Native Type 3` | Dual `.syn`/`.sem` `Symbol` algebra + `@contract(accumulate_errors=True)` remediation + tool interfaces | Python (`BSD-3-Clause`) | [`symbolicai-symai.md`](agentic-and-orchestration/symbolicai-symai.md) |
| **[Synalinks](https://github.com/SynaLinks/synalinks)** | `Native Type 3` | Keras-style JSON-constrained `DataModel` computation DAGs (`Branch`, `&`, `\|`) + `DuckDB`/`LanceDB` `KnowledgeBase` | Python (`Apache-2.0`) | [`synalinks.md`](agentic-and-orchestration/synalinks.md) |
| **[DSPy](https://github.com/stanfordnlp/dspy)** | `LLM SDK -> Type 3` | Typed `Signature` modules + `MIPROv2` compilation + external critic `reward_fn` via `dspy.Refine` | Python (`MIT`) | [`dspy.md`](agentic-and-orchestration/dspy.md) |
| **[OpenSSA](https://github.com/aitomatic/openssa)** | `LLM SDK -> Type 3` | Small Specialist Agents (`DANA`) with `HTPlanner` hierarchical task plans, domain knowledge sets & external tools | Python 3.12+ (`Apache-2.0`) | [`openssa.md`](agentic-and-orchestration/openssa.md) |
| **[Kognitos](https://www.kognitos.com/)** | `Native Type 3 / 6` | Controlled-English process automation + deterministic exception halts & human-reviewed rules (vendor SaaS/VPC) | Proprietary SaaS | [`kognitos.md`](agentic-and-orchestration/kognitos.md) |
| **[AWS Bedrock Automated Reasoning](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-automated-reasoning-checks.html)** | `Native Type 3 / 6` | Auto-formalizes policy docs into `SMT` logic & returns `VALID` / `INVALID` / `TRANSLATION_AMBIGUOUS` rule findings | Managed AWS Cloud | [`aws-automated-reasoning.md`](agentic-and-orchestration/aws-automated-reasoning.md) |
| **3-Level Verification Contrast Ladder** | *Reference* | Contrasts `LangChain`/`CrewAI` (Level 0) & `LangGraph`/`PydanticAI` (Level 1) against Level 2 `Python`, `JVM` & Cloud stacks | Python, JVM & Cloud | [`langchain-vs-neurosymbolic-ladder.md`](agentic-and-orchestration/langchain-vs-neurosymbolic-ladder.md) |

---

## List 4 — Solver-Guided Discovery & Theorem Proving (`solver-guided-discovery/` — `5` Dedicated Dossiers)

| System | Domain & Openness | Neural Proposal + Symbolic Solver Loop | Key Milestone | Dedicated Dossier |
| :--- | :--- | :--- | :--- | :--- |
| **[AlphaGeometry2 + DDAR2](https://github.com/google-deepmind/alphageometry2)** | IMO Geometry *(Symbolic `DDAR2` OSS `Apache-2.0`; Gemini closed)* | `Python`/`C++` `DDAR2` deductive-algebraic closure invokes Gemini MoE + `SKEST` only when deduction saturates | `84%` (`42/50`) IMO `2000–2024` | [`alphageometry2-and-ddar2.md`](solver-guided-discovery/alphageometry2-and-ddar2.md) |
| **[AlphaProof + Lean 4](https://github.com/leanprover/lean4)** | Formal Math *(`Lean 4` OSS `Apache-2.0`; `AlphaProof` RL closed)* | `AlphaZero` MCTS + Test-Time RL verified inside the pure symbolic `Lean 4` dependent type-theory kernel | IMO `2024` Silver (`28/42` pts w/ AG2) | [`alphaproof-lean4.md`](solver-guided-discovery/alphaproof-lean4.md) |
| **[AlphaDev](https://github.com/google-deepmind/alphadev)** | Assembly RL *(`Apache-2.0` research release)* | `AlphaZero` MCTS + exact `0–1` permutation correctness oracle + real CPU cycle-latency measurement | Shipped in LLVM `libc++` (up to `+70%` short `3–5` sort; `~1.7%` `>250k`) | [`alphadev.md`](solver-guided-discovery/alphadev.md) |
| **[AiZynthFinder](https://github.com/MolecularAI/aizynthfinder)** | Retrosynthesis *(`MIT` full OSS)* | `ONNX` expansion/filter neural priors inside MCTS / `Retro*` + `RDKit` `SMARTS` chemical reaction rules | Production pharma synthesis planning on CPU | [`aizynthfinder.md`](solver-guided-discovery/aizynthfinder.md) |
| **[PSALM-V + Fast Downward](https://psalmv.github.io/)** | Robot Planning *(Research prototype; `Fast Downward` `GPL-3.0+`)* | VLM failure-driven `PDDL` belief-tree induction + C++ `Fast Downward` (`lama-first` satisficing search) | `37% -> 74%` partially observed `ALFRED` | [`psalm-v-pddl.md`](solver-guided-discovery/psalm-v-pddl.md) |

---

## List 5 — Formal Agent Laws & Runnable Python Blueprints (`formal-laws/` & `examples/`)

| Mathematical Law & Architectural Blueprint | Dedicated Markdown Guide | Runnable Python 3.10+ Stdlib Script |
| :--- | :--- | :--- |
| **Kambhampati's `LLM-Modulo` Loop (`ICML 2024`)** — Mitigating $0.80^7 \approx 21.0\%$ independent multi-hop decay via deterministic CPU critics | [`formal-laws/llm-modulo-framework.md`](formal-laws/llm-modulo-framework.md) | [`examples/what_is_an_llm_modulo_framework.py`](examples/what_is_an_llm_modulo_framework.py) |
| **Runtime & Formal Verification for AI Agents** — 3-ring pre/post-condition policy gates vs. exhaustive model checking (`Z3`/`TLA+`) | [`formal-laws/formal-verification-for-ai-agents.md`](formal-laws/formal-verification-for-ai-agents.md) | [`examples/formal_verification_for_ai_agents.py`](examples/formal_verification_for_ai_agents.py) |
| **Agent Epistemic Trilemma, $\mathsf{TC}^0$ Circuit Ceiling & Hallucination Floor** — Complexity bounds (`Merrill & Sabharwal`, `Kalai & Vempala`) | [`formal-laws/cap-theorem-and-tc0-ceiling.md`](formal-laws/cap-theorem-and-tc0-ceiling.md) | [`examples/the_cap_theorem_and_tc0_ceiling.py`](examples/the_cap_theorem_and_tc0_ceiling.py) |
| **4-Primitive Neuro-Symbolic Reference Suite** — `UNSAT` core, `Kleene K3`, semi-naive `Datalog` & `LLM-Modulo` convergence | *All 5 subdirectories above* | [`examples/run_neurosymbolic_architecture_primitives.py`](examples/run_neurosymbolic_architecture_primitives.py) |

```bash
for f in examples/*.py; do python3 "$f"; done
```

- **Submit Corrections or Add a Framework:** [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`CITATION.cff`](CITATION.cff) · [`LICENSE`](LICENSE) (`CC BY 4.0` docs/data · `MIT` code).

---

## Selected Architectural Taxonomies & Primary Research Literature

- **[Kautz, H. (AAAI Robert S. Engelmore Memorial Lecture) — The Third AI Summer](https://henrykautz.com/talks/index.html)** — Canonical Type 1–Type 6 taxonomy of neural-symbolic integration patterns.
- **[Kambhampati, S. et al. (ICML 2024) — LLM-Modulo Frameworks for Verifiable Planning](https://arxiv.org/abs/2402.01817)** — Generate-test-critique loop replacing unverified chain-of-thought guessing with sound external critics.
- **[Li, Z. et al. (PLDI 2023) — Scallop: A Language for Neurosymbolic Programming](https://www.scallop-lang.org/)** — Differentiable provenance semirings bridging PyTorch tensors and relational Datalog programs.
- **[Frey, T. (arXiv:2612.11826) — Orthogonal Scaling in Agentic AI: Testing a 0.8B CPU SLM + Symbolic Verification on BFCL V4](https://arxiv.org/abs/2612.11826)** — Evaluates System 1 small-model proposal generation coupled with System 2 symbolic verification against 70B–671B autoregressive baselines.
- **[What Is Neuro-Symbolic AI? End-to-End Architecture, Loops & Design Patterns](https://www.iunera.com/kraken/neuro-symbolic-ai/what-is-neuro-symbolic-ai/)** — Comprehensive engineering breakdown of bidirectional transduction, solver critics, and deterministic guardrails.
- **[2026 Neuro-Symbolic & Agentic Frameworks Map (Python, JVM & Solver Stacks)](https://www.iunera.com/kraken/neuro-symbolic-ai/neuro-symbolic-ai-frameworks-and-agent-platforms-2026/)** — Cross-architecture evaluation comparing graph orchestrators, differentiable logic, and sovereign JVM runtimes.
- **[Enterprise Spring AI / JVM Neuro-Symbolic Platform (YPipe)](https://ypipe.com/)** — Production Type 3/Type 6 architecture unifying Manifold Engine, SmartPipes, KnowledgePipes, and local MCP.
