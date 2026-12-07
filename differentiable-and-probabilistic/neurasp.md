# NeurASP (`azreasoners/NeurASP`): Neural Answer Set Programming & Non-Monotonic Stable-Model Gradients

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[NeurASP](https://github.com/azreasoners/NeurASP)** (no explicit license file in repo; Arizona State University — Yang, Ishay & Lee, *IJCAI* 2020) embeds PyTorch neural networks into **Answer Set Programming (`ASP`)** solved by **[Potassco `Clingo`](https://potassco.org/clingo/)**. Unlike [`DeepProbLog`](deepproblog.md) (which is restricted to positive Horn clauses + stratified negation and compiles `SDD` circuits), `NeurASP` unlocks full **non-monotonic stable-model semantics**, choice rules, and hard integrity constraints (`:- forbidden_state.`) for **NP-complete combinatorial search** (`Sudoku`, Hamiltonian paths, scheduling) coupled with deep perception.

![NeurASP stable-model architecture compared across probabilistic and temporal logic frameworks](../images/deepproblog-pyreason-neurasp-spectrum.png)

---

## 1. Architectural Mechanics

1. **Neural Choice Atoms (`nn(m(e, t), [v_1, ..., v_n])`):** Maps a PyTorch $n$-way classifier over input $t$ into an ASP choice rule selecting exactly one value $v_i$ per ground atom.
2. **Stable-Model Probability Semantics:** Each satisfying ASP stable model (answer set) $I$ surveyed by `Clingo` receives unnormalized probability proportional to the product of neural probabilities of the `nn(...)` choices true in $I$.
3. **Semantic Gradient Without `SDD` Compilation:** Differentiates $\log \sum_{I \models O} P(I)$ directly with respect to neural logits, pushing probability mass *away* from assignments that violate `Clingo` integrity constraints and *toward* valid combinatorial solutions.

---

## 2. Reference `NeurASP` Specification (`PyTorch` + `Clingo`)

```prolog
% Ground candidate edges supplied as facts, e.g.: candidate_edge(edge(a, b)).
% Neural classifier predicts 1 output per candidate edge E (0-indexed as edge_net(0, E, Value))
nn(edge_net(1, E), [true, false]) :- candidate_edge(E).

% Transitive reachability + non-monotonic hard integrity constraint
reachable(X, Y) :- candidate_edge(edge(X, Y)), edge_net(0, edge(X, Y), true).
reachable(X, Z) :- reachable(X, Y), candidate_edge(edge(Y, Z)), edge_net(0, edge(Y, Z), true).
:- sanctioned_pair(X, Z), reachable(X, Z).  % Clingo prunes any answer set violating sanctions!
```

---

## 3. Complexity & Production Trade-Offs

| Axis | Technical Assessment |
| :--- | :--- |
| **Kautz Type & Complexity** | **Type 4 (`Neuro:Symbolic → Neuro`)** · `NP`-complete decision / `#P` enumeration of satisfying stable models for normal & choice programs via `Clingo` CDNL (reaches $\Sigma_2^P$ if full disjunctive ASP rules are used) |
| **Where It Excels** | Problems requiring **hard combinatorial constraints** (grid puzzles, visual `Sudoku`, constrained routing) to supervise neural perception without intermediate ground-truth labels |
| **Scaling Bottleneck** | Exact gradient computation enumerates *all* stable models satisfying the observation—fast when constraints tightly prune the space, slow when under-constrained programs admit `10^5+` answer sets |
| **References & Repo** | Yang, Ishay & Lee, *IJCAI* 2020 ([`arXiv:2307.07700`](https://arxiv.org/abs/2307.07700)) · [`azreasoners/NeurASP`](https://github.com/azreasoners/NeurASP) (no explicit license file in repo) |
