# PyReason (`lab-v2/pyreason`): Numba-Accelerated Open-World `[l, u]` Temporal & Graph Logic

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[PyReason](https://github.com/lab-v2/pyreason)** (`BSD-2-Clause`, subject to ASU PyReason™ trademark guidelines; Arizona State University `lab-v2` — Aditya, Mukherji, Balasubramanian, Shakarian et al., 2023) is a **pure symbolic engine by default**—a deterministic, Numba JIT-compiled Python inference engine implementing **Generalized Annotated Logic (`GAL`)** over temporal property graphs (`NetworkX` / `GraphML`). It has no built-in neural networks, gradients, or differentiability out-of-the-box, and becomes a **Kautz Type 3 (`Neuro | Symbolic`)** architecture only when paired externally with separate ML/RL/LNN wrappers (such as `lab-v2/pyreason-rl-sim` or `lab-v2/lnn-pyreason-poc`). By eschewing `#P`-hard probabilistic circuit compilation in favor of polynomial fixpoint deduction, `PyReason` scales open-world interval reasoning ($[l, u] \subseteq [0, 1]$) and full rule-firing provenance traces across tens of thousands of graph edges on standard CPUs.

![PyReason open-world temporal graph fixpoints compared with DeepProbLog and NeurASP](../images/deepproblog-pyreason-neurasp-spectrum.png)

---

## 1. Architectural Mechanics

1. **Closed Truth-Interval Annotations (`[l, u]`):** Every node and edge predicate carries lower and upper bounds $[l, u] \subseteq [0, 1]$ at each discrete timestep $t \in [0, T_{\max}]$—representing full ignorance as $[0, 1]$, certainty as $[1, 1]$ or $[0, 0]$, external neural confidence inputs as $[p, 1.0]$, and logical inconsistency when $l > u$.
2. **Discrete Temporal Delay Rules (`<-Δt`):** Rules specify exact propagation delays across graph hops (e.g., supply-chain disruption cascades, epidemic spread, or cyber lateral movement at $t+1, t+2, \dots$).
3. **Zero-Retrain Explainable Traceability:** Emits exact per-timestep atom-provenance tables recording which ground rule and upstream neighbors tightened a node's `[l, u]` bound.

---

## 2. Runnable Python Pattern (`PyReason` Temporal Cascade)

```python
import networkx as nx
import pyreason as pr

g = nx.DiGraph()
g.add_node("wafer_fab_tw", disrupted=1)  # graph_attribute_parsing defaults =1 to [1, 1]
g.add_node("tier1_ecu_de")
g.add_node("assembly_munich")
g.add_edge("wafer_fab_tw", "tier1_ecu_de", supplies=1)
g.add_edge("tier1_ecu_de", "assembly_munich", supplies=1)

pr.settings.verbose = False
pr.load_graph(g)
pr.add_rule(pr.Rule("shortage_risk(Y) : [0.85, 1.0] <-1 disrupted(X) : [1, 1], supplies(X, Y) : [1, 1]", "r_hop1"))
pr.add_rule(pr.Rule("shortage_risk(Z) : [0.70, 1.0] <-1 shortage_risk(Y) : [0.8, 1.0], supplies(Y, Z) : [1, 1]", "r_hop2"))

interpretation = pr.reason(timesteps=3)
print(pr.filter_and_sort_nodes(interpretation, ["shortage_risk"]))
```

---

## 3. Complexity & Production Trade-Offs

| Axis | Technical Assessment |
| :--- | :--- |
| **Kautz Type & Complexity** | **Pure Symbolic** (`Kautz Type 3` only when coupled externally with ML/RL/LNN wrappers) · Polynomial-time Numba-compiled CPU fixpoint iteration over discrete timesteps $T_{\max}$ and ground rules $|R|$ |
| **Where It Excels** | Multi-timestep supply-chain, defense/intelligence, biological pathway, and cyber-threat cascade reasoning over `10^3–10^5` attributed graph edges |
| **Trade-Offs** | Pure symbolic forward inference engine only (contains no neural networks or gradient backpropagation; operates over in-memory `NetworkX` graphs rather than live SQL engines) |
| **References & Repo** | Aditya et al., *AAAI Spring Symposium* 2023 ([`arXiv:2302.13482`](https://arxiv.org/abs/2302.13482)) · [`lab-v2/pyreason`](https://github.com/lab-v2/pyreason) (`BSD-2-Clause`) |
