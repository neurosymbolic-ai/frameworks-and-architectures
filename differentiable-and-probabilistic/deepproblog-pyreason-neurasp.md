# DeepProbLog, PyReason & NeurASP: Probabilistic Circuits, Annotated Temporal Graphs, and Neural ASP

[← `Frameworks & Architectures` Master List](../README.md) · [📊 Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Bridging deep perception with formal declarative logic has yielded three distinct algorithmic schools in academic [neuro-symbolic AI](https://www.iunera.com/kraken/neuro-symbolic-ai/what-is-neuro-symbolic-ai/): exact knowledge compilation via Sentential Decision Diagrams (**[DeepProbLog](https://github.com/ML-KULeuven/deepproblog)**, [Manhaeve et al., NeurIPS 2018](https://arxiv.org/abs/1805.10872)), generalized annotated temporal graph fixpoints (**[PyReason](https://github.com/lab-v2/pyreason)**, [Aditya et al., 2023](https://arxiv.org/abs/2302.13482)), and Answer Set Programming stable-model semantics over neural atoms (**[NeurASP](https://github.com/azreasoners/NeurASP)**, [Yang, Ishay & Lee, IJCAI 2020](https://arxiv.org/abs/2307.07700)). Comparing all three side-by-side clarifies the exact complexity trade-off between **exact probabilistic gradients**, **open-world temporal graph scalability**, and **NP-hard non-monotonic constraint solving**.

---

## Architectural Mechanics

1. **DeepProbLog (KU Leuven — Exact WMC over SDDs):** Extends probabilistic Prolog (`ProbLog`) with **neural predicates** `nn(net_name, [Input], Output, [Domain])`. Neural softmax distributions parameterize mutually exclusive Annotated Disjunctions. To evaluate a query $q$ and compute exact $\partial P(q)/\partial \theta$, DeepProbLog grounds relevant Horn proofs and compiles the propositional lineage formula into a canonical **Sentential Decision Diagram (SDD)**, enabling exact Weighted Model Counting (WMC) and semiring gradient evaluation in linear time *in the size of the compiled SDD*—at the cost of `#P`-hard worst-case SDD compilation.
2. **NeurASP (Arizona State University — Stable Models via Clingo):** Treats a neural network's $k$-class softmax output on input $t$ as a probabilistic choice atom `nn(m(1, t), [c_1, ..., c_k])` inside an **Answer Set Program** solved by **Clingo**. Probability of a stable model $I$ is the product of chosen neural class probabilities, allowing non-monotonic negation-as-failure (`not`), integrity constraints (`:- bad_state.`), and combinatorial search (`Sudoku`, `Shortest Path`) to guide PyTorch gradient updates without SDD circuit compilation—at the cost of enumerating satisfying stable models.
3. **PyReason (ASU `lab-v2` — Numba-Accelerated Annotated Temporal Logic):** Abandons end-to-end backpropagation and `#P` WMC in favor of fast, explainable forward deduction over `NetworkX` / `GraphML` property graphs. Nodes and edges carry closed truth intervals $[l, u] \subseteq [0, 1]$ across discrete timesteps $t = 0, 1, \dots, T_{\max}$, evaluated via **Numba JIT**-compiled fixpoint loops with full per-timestep rule firing provenance traces.

![DeepProbLog SDDs, NeurASP stable models, and PyReason temporal graphs compared across complexity and runtime integration](../images/deepproblog-pyreason-neurasp-spectrum.png)

---

## Reference Multi-Paradigm Specifications (`DeepProbLog` / `NeurASP` / `PyReason`)

```prolog
% --- 1. DeepProbLog: Neural Predicate + Horn Clause Compiled to an SDD ---
nn(mnist_net, [ImgX], Digit, [0,1,2,3,4,5,6,7,8,9]) :: digit(ImgX, Digit).
addition(ImgA, ImgB, Sum) :- digit(ImgA, A), digit(ImgB, B), Sum is A + B.

% --- 2. NeurASP: Neural Choice Atom + Integrity Constraint Solved by Clingo ---
nn(edge_classifier(1, E), [true, false]) :- candidate_edge(E).
reachable(X, Y) :- edge_classifier(1, edge(X, Y), true).
reachable(X, Z) :- reachable(X, Y), edge_classifier(1, edge(Y, Z), true).
:- forbidden_pair(X, Z), reachable(X, Z).  % Hard non-monotonic integrity constraint
```

```python
# --- 3. PyReason: Open-World [L, U] Temporal Graph Deduction (Numba JIT) ---
import networkx as nx
import pyreason as pr

g = nx.DiGraph()
g.add_node("supplier_a", delayed=1)
g.add_node("tier2_wafer", critical=1)
g.add_node("plant_munich")
g.add_edge("tier2_wafer", "supplier_a", supplies=1)
g.add_edge("supplier_a", "plant_munich", supplies=1)

pr.settings.verbose = False
pr.load_graph(g)
# Propagate [0.8, 1.0] risk interval at t+1 when upstream supplier is delayed or at risk
pr.add_rule(pr.Rule("at_risk(Y) : [0.8, 1.0] <-1 delayed(X) : [1, 1], supplies(X, Y) : [1, 1]", "r_direct"))
pr.add_rule(pr.Rule("at_risk(Z) : [0.7, 1.0] <-1 at_risk(Y) : [0.8, 1.0], supplies(Y, Z) : [1, 1]", "r_cascade"))

interpretation = pr.reason(timesteps=3)
df_nodes = pr.filter_and_sort_nodes(interpretation, ["at_risk"])
print(df_nodes)
```

---

## Multi-Axis Architecture Scorecard

| Evaluation Axis | DeepProbLog (ProbLog + SDDs) | NeurASP (PyTorch + Clingo ASP) | PyReason (Annotated Temporal Graph) | Scoped CPU Runtime Baseline |
| :--- | :--- | :--- | :--- | :--- |
| **Kautz Taxonomy Type (1–6)** | **Type 4 (`Neuro:Symbolic → Neuro`)** — exact SDD WMC gradients into PyTorch | **Type 4** — ASP stable-model gradients & hard integrity constraints | **Type 3 (`Neuro \| Symbolic`)** — neural scores ground `[l, u]` temporal graph fixpoints | **Type 3 / Type 6 (`Neuro ⇄ Symbolic`)** — local `800M–32B` + Zero-ETL SQL + precondition gates |
| **Time / Compute Complexity** | **`#P`-hard** SDD compilation ($O(2^{\text{tw}})$); linear WMC once compiled | **NP-complete / `#P`** stable model enumeration over grounded ASP rules | Polynomial $O(T_{\max} \cdot \|R\| \cdot \Delta_{\text{graph}})$ Numba JIT fixpoint | $O(1)$ [`22.0 ms` span grounding](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor) + $O(\log N)$ SQL + $O(\|R\|)$ rule check |
| **Retraining / Weight-Update Cost** | Trains perception backbones end-to-end; high per-batch SDD compilation overhead | Trains perception backbones end-to-end via stable-model probability gradients | **Zero-retrain** inference engine over pre-scored graphs | **Zero-retrain**; declarative rules & SQL schemas update immediately |
| **CPU / GPU Hardware Footprint** | Single-core CPU bottleneck in SDD compiler + GPU for PyTorch | Multi-core CPU (`Clingo`) + GPU (`PyTorch`) | Multi-core CPU (Numba JIT) with `1–16 GB` RAM depending on graph density | Standard CPU (`15–250 W`) running `800M–32B` models + relational DBs |
| **Typical Inference Latency** | `10 ms–10+ s` (blows up rapidly past ~`30–100` correlated ground variables) | `10 ms–5 s` depending on stable-model count | Milliseconds to seconds over `10^3–10^5` graph edges | Sub-second interactive tool/SQL verification (`YPipe Manifold Engine`, [`BFCL V4`](https://gorilla.cs.berkeley.edu/leaderboard.html)) |
| **Production Fit & Trade-offs** | Gold standard for mathematically exact probabilistic logic learning on compact relational domains | Ideal when non-monotonic constraints (`Sudoku`, scheduling, integrity rules) regularize neural classifiers | Strong for explainable temporal cascades (cyber-threat, supply-chain spread) over static/batch graphs | Optimal for unstructured documents, live multi-table SQL (`KnowledgePipes`), and governed tool execution (`Couplings`) |

---

## Engineering Trade-Offs & Limitations

* **Knowledge Compilation vs. Grounding Wall:** DeepProbLog computes *exact* gradients without sampling variance, but SDD treewidth grows exponentially on cyclic relational graphs. Approximate provenance engines (see [`Scallop`](scallop.md)) or forward interval engines (`PyReason`) trade exact WMC for polynomial scaling.
* **Stable Model Enumeration Overhead in `NeurASP`:** Computing the exact semantic loss in `NeurASP` requires finding *all* stable models consistent with an observation—fast when constraints tightly prune the search space to a few solutions, but intractable when under-constrained programs admit millions of answer sets.

## Primary References

* Robin Manhaeve, Sebastijan Dumančić, Angelika Kimmig, Thomas Demeester, Luc De Raedt, *"DeepProbLog: Neural Probabilistic Logic Programming"*, NeurIPS 2018: https://arxiv.org/abs/1805.10872 (`ML-KULeuven/deepproblog`: https://github.com/ML-KULeuven/deepproblog)
* Zhun Yang, Adam Ishay, Joohyung Lee, *"NeurASP: Embracing Neural Networks into Answer Set Programming"*, IJCAI 2020: https://arxiv.org/abs/2307.07700 (`azreasoners/NeurASP`: https://github.com/azreasoners/NeurASP)
* Dyuman Aditya, Kaustuv Mukherji, Srikar Balasubramanian, Abhiramajaraman, Paulo Shakarian, *"PyReason: Software for Open World Temporal Logic"*, AAAI Spring Symposium 2023: https://arxiv.org/abs/2302.13482 (`lab-v2/pyreason`: https://github.com/lab-v2/pyreason)
