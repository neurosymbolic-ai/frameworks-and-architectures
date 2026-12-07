# NeuPSL (`linqs/neupsl-ijcai23`): Neural Probabilistic Soft Logic & Convex HL-MRF Inference

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[NeuPSL](https://github.com/linqs/neupsl-ijcai23)** (`Apache-2.0`, UC Santa Cruz LINQS Lab — Pryor, Dickens, Augustine, Albalak, Wang & Getoor, *IJCAI* 2023) unifies deep PyTorch/TensorFlow neural networks with **Probabilistic Soft Logic (`PSL`)**. Whereas discrete `MAP` inference in Markov Logic Networks or [`NeurASP`](neurasp.md) is **NP-hard**, `NeuPSL` relaxes logical clauses via the **Łukasiewicz t-norm** into a **Hinge-Loss Markov Random Field (`HL-MRF`)** whose `MAP` inference—when neural weights/outputs are held fixed—is a **convex quadratic program solvable in polynomial time** via `ADMM` (*Alternating Direction Method of Multipliers*), while joint end-to-end learning of neural parameters through the energy objective remains non-convex.

---

## 1. Architectural Mechanics

1. **Łukasiewicz Hinge-Loss Potentials:** A weighted logical rule $w : B_1 \wedge B_2 \rightarrow H$ compiles into a convex continuous distance-to-satisfaction potential $\phi(y) = w \cdot \max(0, y_{B_1} + y_{B_2} - y_H - 1)^p$ ($p \in \{1, 2\}$) over soft truth assignments $y \in [0, 1]^N$.
2. **Scalable Consensus `ADMM` Solver:** Decomposes tens of thousands of coupled relational ground rules across parallel CPU threads, converging quickly to the **globally optimal** collective assignment across all entities simultaneously.
3. **End-to-End Energy-Based Backpropagation:** Differentiates through the `HL-MRF` energy objective to update upstream neural classifiers (referred to conceptually as deep predicates) using global collective consistency signals (e.g., citation network homophily, entity resolution transitivity, visual scene graphs).

---

## 2. Illustrative `NeuPSL` Rule Pattern (`.psl` + Python/Java Coupling)

In `linqs/neupsl-ijcai23`, `.psl` rule files are not run standalone: an experiment JSON configuration and Python wrapper couple `PyTorch`/`TensorFlow` neural models to the Java `PSL` `.jar` `ADMM` engine so deep-predicate potentials and gradients flow across the Python–Java boundary.

```text
// Illustrative collective entity resolution + transitive equivalence rules (.psl syntax)
10.0: NeuralSim(MentionA, MentionB) & SameEntity(MentionB, MentionC) -> SameEntity(MentionA, MentionC) ^2
5.0:  NeuralSim(MentionA, MentionB) & IncompatibleJurisdiction(MentionA, MentionB) -> !SameEntity(MentionA, MentionB) ^2
```

---

## 3. Complexity & Production Trade-Offs

| Axis | Technical Assessment |
| :--- | :--- |
| **Kautz Type & Complexity** | **Type 4 / Type 5** · **Convex polynomial-time** `HL-MRF` `MAP` optimization via parallel `ADMM` for fixed neural outputs (avoids `#P` `SDD` blowup; end-to-end neural parameter learning is non-convex) |
| **Where It Excels** | Large-scale collective classification, link prediction, entity resolution, and fairness/consistency-constrained ML over `10^4–10^6` ground relational atoms |
| **Trade-Offs** | Outputs continuous soft truth degrees $y_i \in [0, 1]$ rather than discrete `UNSAT` counterexample proofs or exact discrete counts |
| **References & Repo** | Pryor et al., *IJCAI* 2023 ([`arXiv:2205.14268`](https://arxiv.org/abs/2205.14268)) · [`linqs/neupsl-ijcai23`](https://github.com/linqs/neupsl-ijcai23) (`Apache-2.0`) |
