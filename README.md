# Neuro-Symbolic AI Frameworks, Enterprise JVM Stacks & Formal Agent Architectures [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Curated engineering directory, **Henry Kautz Type `1–6` classification matrix**, **Python & Enterprise Java (`JVM`) verification ladder**, and **dedicated deep-dive Markdown dossiers (`1` framework = `1` standalone technical guide)** across **`26` Neuro-Symbolic SDKs, Enterprise JVM Stacks (`Spring AI`, `LangChain4j`, `Embabel` `GOAP`, `Timefold`, `Drools/DMN`, `Apache Jena/RDF4J`, `YPipe`), Differentiable Logics, Solver-Guided Discovery Systems, and Formal Agent Laws**.

> **🧭 Complete `neurosymbolic-ai` Ecosystem:**
> - **1. [`symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)** — Convert raw prose, PDFs & Markdown into discrete symbols & `JSON-LD` (`GLiNER`, [`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor), `Docling`, [`iunera/json-ld-markdown`](https://github.com/iunera/json-ld-markdown)).
> - **2. [`ontologies-and-schemas`](https://github.com/neurosymbolic-ai/ontologies-and-schemas)** — Ground symbols in `Schema.org`, `SNOMED CT`, `FIBO`, `W3C DPV`, `PROV-O`, `SHACL` & `NVIDIA Auto Ontology`.
> - **3. [`symbolic-ai-engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)** — Pure deterministic solvers (`Datalog`, `Prolog`, `ASP/Clingo`, `SMT/Z3`, `Drools`, `E-Graphs`, `PDDL`, `Lean 4`, `AGM`).
> - **4. `frameworks-and-architectures` *(This Repo)*** — [Interactive Web Matrix (`31` Pages)](https://neurosymbolic-ai.github.io/frameworks-and-architectures/) · [`26-Framework CSV`](data/frameworks-and-architectures-matrix.csv)
> - **5. [`reasoning-datasets-and-benchmarks`](https://github.com/neurosymbolic-ai/reasoning-datasets-and-benchmarks)** — Evaluation suites where pure LLMs fail (`ARC-AGI`, `BFCL V4`, `FOLIO`, `AGM-Bench`, `GSM-Symbolic`, `PlanBench`).
> - **6. [`mcp-and-agent-security`](https://github.com/neurosymbolic-ai/mcp-and-agent-security)** — MCP scanners, sandboxes, safe `Text-to-SQL` & deterministic pre-execution airlocks.

---

## List 1 — Enterprise Java & JVM Neuro-Symbolic Stacks (`jvm-and-enterprise-java/` — `7` Dedicated Dossiers)

Enterprise production backends run overwhelmingly on the **JVM (`Java 17/21+` & `Kotlin`)**, where neural orchestrators (`Spring AI`, `LangChain4j`), symbolic `GOAP` planners (`Embabel`), constraint solvers (`Timefold`), `DMN`/rule engines (`Drools`), `SHACL` triple stores (`Jena`/`RDF4J`), and `INT8` `ONNX` symbolizers execute **in-process with zero Python IPC overhead**:

| JVM Framework / Platform | Kautz Type | Symbolic Planning, Rule or Verification Core | License & Stack | Dedicated Dossier |
| :--- | :---: | :--- | :---: | :--- |
| **[Spring AI](https://github.com/spring-projects/spring-ai)** | `Lvl 1 -> Type 3/6` | `CallAdvisor` / `ToolCallingAdvisor` critic rings + `ToolCallback` + Java `MCP` SDK + `SpEL`/solver hooks | Java 17+ (`Apache-2.0`) | [`spring-ai.md`](jvm-and-enterprise-java/spring-ai.md) |
| **[LangChain4j](https://github.com/langchain4j/langchain4j) & [Quarkus LangChain4j](https://github.com/quarkiverse/quarkus-langchain4j)** | `Lvl 1 -> Type 3` | Compile-time `@AiService` interfaces + **`OutputGuardrail` `reprompt` loop** + `GraalVM` native binaries | Java 17+ (`Apache-2.0`) | [`langchain4j-and-quarkus.md`](jvm-and-enterprise-java/langchain4j-and-quarkus.md) |
| **[Embabel (`embabel-agent`)](https://github.com/embabel/embabel-agent)** *(Rod Johnson)* | `Type 3 / Type 6` | Deterministic symbolic **`GOAP` (`STRIPS`/`A*`) action planner** over typed JVM domain models + `OODA` replanning | Kotlin / Java 21 (`Apache-2.0`) | [`embabel-agent-goap.md`](jvm-and-enterprise-java/embabel-agent-goap.md) |
| **[Timefold Solver](https://github.com/TimefoldAI/timefold-solver)** | `Type 3` | Incremental `Bavet` `ConstraintStreams` (`100k+` evals/sec/core) guaranteeing `0hard` scheduling/routing violations | Java / Kotlin (`Apache-2.0`) | [`timefold-solver.md`](jvm-and-enterprise-java/timefold-solver.md) |
| **[Apache KIE (`Drools`, `Kogito` & `OMG DMN`)](https://github.com/apache/incubator-kie-drools)** | `Type 3 / Type 6` | `Phreak` production rules + **`insertLogical` JTMS truth maintenance** + auditable `OMG DMN` (`FEEL`) decision tables | Java 17+ (`Apache-2.0`) | [`apache-kie-drools-kogito-dmn.md`](jvm-and-enterprise-java/apache-kie-drools-kogito-dmn.md) |
| **[Apache Jena](https://github.com/apache/jena) & [Eclipse RDF4J](https://github.com/eclipse-rdf4j/rdf4j)** | `Type 3` | Forward `RETE` / backward `SLD` `OWL` reasoners + transactional **`ShaclSail` closed-world `JSON-LD`/`RDF` commit gate** | Java 17+ (`Apache-2.0` / `EDL`) | [`apache-jena-and-rdf4j.md`](jvm-and-enterprise-java/apache-jena-and-rdf4j.md) |
| **[YPipe (`Manifold Engine` + `SmartPipes` + `KnowledgePipes`)](https://ypipe.com/)** | `Type 3 / Type 6` | Turnkey JVM + polyglot platform: `22 ms` `INT8` symbolizer + ontologies/Zero-ETL SQL + `Kleene K3` precondition gates | Java / Polyglot (`On-Prem`) | [`ypipe-manifold-platform.md`](jvm-and-enterprise-java/ypipe-manifold-platform.md) |

---

## List 2 — Differentiable, Probabilistic & `ILP` Logic SDKs (`differentiable-and-probabilistic/` — `8` Dedicated Dossiers)

| Framework | Kautz Type | Symbolic & Mathematical Mechanism | Stack & License | Dedicated Dossier |
| :--- | :---: | :--- | :---: | :--- |
| **[Scallop (`scallopy`)](https://github.com/scallop-lang/scallop)** | `Type 4` | Rust semi-naive **Datalog** + differentiable `difftopkproofs` provenance semirings | Rust / Python (`MIT`) | [`scallop.md`](differentiable-and-probabilistic/scallop.md) |
| **[DeepProbLog](https://github.com/ML-KULeuven/deepproblog)** | `Type 4` | Neural predicates (`nn/4`) inside Prolog + exact **`SDD` weighted model counting** | Python / Prolog (`Apache-2.0`) | [`deepproblog.md`](differentiable-and-probabilistic/deepproblog.md) |
| **[NeurASP](https://github.com/azreasoners/NeurASP)** | `Type 4` | Semantic gradients through **`Potassco Clingo` Answer Set Programming** stable models | Python / ASP (`MIT`) | [`neurasp.md`](differentiable-and-probabilistic/neurasp.md) |
| **[PyReason](https://github.com/lab-v2/pyreason)** | `Type 3` | Numba JIT open-world **`[l, u]` temporal & graph logic** fixpoints with trace provenance | Python (`BSD-3`) | [`pyreason.md`](differentiable-and-probabilistic/pyreason.md) |
| **[LTNtorch](https://github.com/tommasocarraro/LTNtorch)** | `Type 5` | **Logic Tensor Networks** compiling First-Order Logic into fuzzy Real Logic `SatAgg` tensors | PyTorch (`MIT`) | [`ltntorch.md`](differentiable-and-probabilistic/ltntorch.md) |
| **[IBM Logical Neural Networks (`LNN`)](https://github.com/IBM/LNN)** | `Type 5` | `1-to-1` syntax-isomorphic neurons with **omnidirectional `[L, U]` bounds** & contradiction alerts | Python (`Apache-2.0`) | [`ibm-lnn.md`](differentiable-and-probabilistic/ibm-lnn.md) |
| **[NeuPSL](https://github.com/linqs/neupsl)** | `Type 4 / 5` | **Neural Probabilistic Soft Logic** solving Łukasiewicz Hinge-Loss MRFs in convex `ADMM` polynomial time | Python (`Apache-2.0`) | [`neupsl.md`](differentiable-and-probabilistic/neupsl.md) |
| **[DomiKnowS](https://github.com/HLR/DomiKnowS)** | `Type 3 / 4` | Declarative Python ontology constraints compiled to Primal-Dual loss + **exact test-time `ILP` decoding** | Python (`Apache-2.0`) | [`domiknows.md`](differentiable-and-probabilistic/domiknows.md) |

---

## List 3 — Python & Cloud Neuro-Symbolic Agent / Verification Stacks (`agentic-and-orchestration/` — `7` Guides)

| Framework / Service | Kautz Type | Symbolic Verification & State Layer | Stack & License | Dedicated Dossier |
| :--- | :---: | :--- | :---: | :--- |
| **[SymbolicAI (`symai`)](https://github.com/ExtensityAI/symbolicai)** | `Type 3` | Dual `.syn`/`.sem` `Symbol` algebra + `@contract` precondition/postcondition remediation + `Z3`/`Wolfram` | Python (`BSD-3`) | [`symbolicai-symai.md`](agentic-and-orchestration/symbolicai-symai.md) |
| **[Synalinks](https://github.com/SynaLinks/synalinks)** | `Type 3` | Keras-style typed `DataModel` computation DAGs (`Branch`, `&`, `\|`) + `Neo4j`/`DuckDB` | Python (`Apache-2.0`) | [`synalinks.md`](agentic-and-orchestration/synalinks.md) |
| **[DSPy](https://github.com/stanfordnlp/dspy)** | `Lvl 1 -> Type 3` | Typed `Signature` modules + `MIPROv2` compilation + `dspy.Refine` symbolic critic loops | Python (`MIT`) | [`dspy.md`](agentic-and-orchestration/dspy.md) |
| **[OpenSSA](https://github.com/aitomatic/openssa)** | `Type 3 / 6` | Industrial Small Specialist Agents with explicit `DANA` domain KBs & Hierarchical Task Plans (`HTP`) | Python (`Apache-2.0`) | [`openssa.md`](agentic-and-orchestration/openssa.md) |
| **[Kognitos](https://www.kognitos.com/)** | `Type 3 / 6` | Controlled-English grammar interpreter + deterministic halt & human-taught symbolic exception rules | Enterprise SaaS | [`kognitos.md`](agentic-and-orchestration/kognitos.md) |
| **[AWS Bedrock Automated Reasoning](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-automated-reasoning-checks.html)** | `Type 3 / 6` | Auto-formalizes policy docs into `SMT` theories & proves LLM claims `VALID` / `INVALID` with counterexamples | AWS Cloud | [`aws-automated-reasoning.md`](agentic-and-orchestration/aws-automated-reasoning.md) |
| **3-Level Verification Contrast Ladder** | *Reference* | Contrasts `LangChain`/`CrewAI` (Level 0) & `LangGraph`/`PydanticAI` (Level 1) against Level 2 `Python` & `JVM` stacks | Python & JVM | [`langchain-vs-neurosymbolic-ladder.md`](agentic-and-orchestration/langchain-vs-neurosymbolic-ladder.md) |

---

## List 4 — Solver-Guided Discovery & Theorem Proving (`solver-guided-discovery/` — `5` Dedicated Dossiers)

| System | Domain | Neural Proposal + Symbolic Solver Loop | Key Milestone | Dedicated Dossier |
| :--- | :--- | :--- | :--- | :--- |
| **[AlphaGeometry2 + DDAR2](https://github.com/google-deepmind/alphageometry)** | IMO Geometry | `C++` `DDAR2` deductive/algebraic closure invokes Gemini only when deduction saturates | `84%` (`42/50`) IMO `2000–2024` | [`alphageometry2-and-ddar2.md`](solver-guided-discovery/alphageometry2-and-ddar2.md) |
| **[AlphaProof + Lean 4](https://github.com/leanprover/lean4)** | Formal Math | `AlphaZero` MCTS + Test-Time RL inside the exact `Lean 4` dependent type-theory kernel | IMO `2024` Silver (`28/42` pts) | [`alphaproof-lean4.md`](solver-guided-discovery/alphaproof-lean4.md) |
| **[AlphaDev](https://github.com/google-deepmind/alphadev)** | Assembly Synthesis | MCTS + `0–1` symbolic permutation correctness oracle + CPU latency measurement | Shipped in LLVM `libc++` (`+70%` `sort3`) | [`alphadev.md`](solver-guided-discovery/alphadev.md) |
| **[AiZynthFinder](https://github.com/MolecularAI/aizynthfinder)** | Retrosynthesis | `ONNX` template/filter priors inside MCTS / `Retro*` + `RDKit` `SMARTS` rules | Production pharma discovery on CPU | [`aizynthfinder.md`](solver-guided-discovery/aizynthfinder.md) |
| **[PSALM-V + PDDL](https://psalmv.github.io/)** | Robot Planning | Induces `PDDL` action preconditions/effects from execution failures + `Fast Downward` | Zero-hallucination block plans | [`psalm-v-pddl.md`](solver-guided-discovery/psalm-v-pddl.md) |

---

## List 5 — Formal Agent Laws & Runnable Python Blueprints (`formal-laws/` & `examples/`)

| Mathematical Law & Architectural Blueprint | Dedicated Markdown Guide | Runnable Python 3.10+ Stdlib Script |
| :--- | :--- | :--- |
| **Kambhampati's `LLM-Modulo` Loop (`ICML 2024`)** — Solving $0.80^7 = 20.9\%$ multi-hop decay via 4 deterministic CPU critics | [`formal-laws/llm-modulo-framework.md`](formal-laws/llm-modulo-framework.md) | [`examples/what_is_an_llm_modulo_framework.py`](examples/what_is_an_llm_modulo_framework.py) |
| **Formal Verification for AI Agents** — 3-ring pre/post-condition invariants & proof certificates vs. "Vibe Operations" | [`formal-laws/formal-verification-for-ai-agents.md`](formal-laws/formal-verification-for-ai-agents.md) | [`examples/formal_verification_for_ai_agents.py`](examples/formal_verification_for_ai_agents.py) |
| **Agent CAP Theorem, $\mathsf{TC}^0$ Circuit Ceiling & Hallucination Floor** — Complexity bounds on pure Transformers | [`formal-laws/cap-theorem-and-tc0-ceiling.md`](formal-laws/cap-theorem-and-tc0-ceiling.md) | [`examples/the_cap_theorem_and_tc0_ceiling.py`](examples/the_cap_theorem_and_tc0_ceiling.py) |
| **4-Primitive Neuro-Symbolic Reference Suite** — `UNSAT` core, `Kleene K3`, semi-naive `Datalog` & `LLM-Modulo` convergence | *All 5 subdirectories above* | [`examples/run_neurosymbolic_architecture_primitives.py`](examples/run_neurosymbolic_architecture_primitives.py) |

```bash
for f in examples/*.py; do python3 "$f"; done
```

- **Contribute / Propose a Framework:** [`CONTRIBUTING.md`](CONTRIBUTING.md) · [`CITATION.cff`](CITATION.cff) · [`LICENSE`](LICENSE) (`CC BY 4.0` docs/data · `MIT` code).

---

## Selected Architectural Taxonomies & Primary Research Literature

- **[Kautz, H. (AAAI Robert S. Engelmore Memorial Lecture) — The Third AI Summer](https://henrykautz.com/talks/index.html)** — Canonical Type 1–Type 6 taxonomy of neural-symbolic integration patterns.
- **[Kambhampati, S. et al. (ICML 2024) — LLM-Modulo Frameworks for Verifiable Planning](https://arxiv.org/abs/2402.01817)** — Generate-test-critique loop replacing unverified chain-of-thought guessing with sound external critics.
- **[Li, Z. et al. (PLDI 2023) — Scallop: A Language for Neurosymbolic Programming](https://www.scallop-lang.org/)** — Differentiable provenance semirings bridging PyTorch tensors and relational Datalog programs.
- **[What Is Neuro-Symbolic AI? End-to-End Architecture, Loops & Design Patterns](https://www.iunera.com/kraken/neuro-symbolic-ai/what-is-neuro-symbolic-ai/)** — Comprehensive engineering breakdown of bidirectional transduction, solver critics, and deterministic guardrails.
- **[2026 Neuro-Symbolic & Agentic Frameworks Map (Python, JVM & Solver Stacks)](https://www.iunera.com/kraken/neuro-symbolic-ai/neuro-symbolic-ai-frameworks-and-agent-platforms-2026/)** — Cross-architecture evaluation comparing graph orchestrators, differentiable logic, and sovereign JVM runtimes.
- **[Enterprise Spring AI / JVM Neuro-Symbolic Platform (YPipe)](https://ypipe.com/)** — Production Type 3/Type 6 architecture unifying Manifold Engine, SmartPipes, KnowledgePipes, and local MCP.
