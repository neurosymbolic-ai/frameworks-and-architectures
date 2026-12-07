# Scallop: Differentiable Provenance Semirings and Datalog Complexity Bounds

[← `Frameworks & Architectures` Master List](../README.md) · [📊 Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Training a neural perception backbone end-to-end through recursive relational rules traditionally hits a `#P`-hard wall: exact probabilistic logic (such as ProbLog) compiles derivation trees into Sentential Decision Diagrams (SDDs) whose Weighted Model Counting (WMC) explodes exponentially with rule depth. Introduced at **NeurIPS 2021** ([Huang et al., *NeurIPS* 2021](https://proceedings.neurips.cc/paper/2021/hash/d367eef13f90793bd8121e2f675f0dc2-Abstract.html)) and **PLDI 2023** ([Li, Huang & Naik, University of Pennsylvania, `arXiv:2304.04812`](https://arxiv.org/abs/2304.04812); [`scallop-lang/scallop`](https://github.com/scallop-lang/scallop), `MIT`), **Scallop** resolves this bottleneck via a high-performance **Rust** Datalog compiler/runtime parameterized over tunable **differentiable provenance semirings** (`difftopkproofs`, `diffminmaxprob`, `diffaddmultprob`) bridged directly to PyTorch autograd (`scallopy`).

---

## Architectural Mechanics

Scallop separates relational logic specification (`.scl` Datalog with recursion, aggregation, and stratified negation) from algebraic uncertainty propagation:

1. **Algebraic Provenance Semiring $(\mathbb{T}, \oplus, \otimes, \mathbf{0}, \mathbf{1}, \ominus)$:** Every ground relational tuple carries a provenance tag $t \in \mathbb{T}$. Disjunction across alternative derivations applies $\oplus$, conjunction across join bodies applies $\otimes$, and stratified negation applies $\ominus$:
   * `diffminmaxprob`: Differentiable counterpart to the non-differentiable discrete `minmaxprob` semiring, approximating disjunction/conjunction via $\max(a, b)$ and $\min(a, b)$ in $O(1)$ per operation while passing sparse subgradients.
   * `diffaddmultprob`: Assumes independence ($a + b - ab$ / $a \cdot b$) for fast $O(1)$ tensor propagation.
   * `difftopkproofs` ($k$-Top Proofs): Maintains at most the $k$ highest-probability conjunctive proof clauses in Disjunctive Normal Form (DNF) at every intermediate tuple, performing exact WMC *only* over that bounded $k$-subset—preserving faithful Boolean correlation handling (e.g., $A \wedge \neg A = \mathbf{0}$) while bounding per-tuple tag size by $O(k)$.
2. **Rust Semi-Naive Fixpoint Engine + `scallopy` Autograd:** Written in Rust (`sclc`, `scli`), Scallop executes semi-naive bottom-up Datalog evaluation across batched CPU threads and exposes a custom `torch.autograd.Function` so $\partial \mathcal{L} / \partial p_{\text{fact}}$ flows seamlessly back into upstream CNN, ViT, or Transformer weights.

![Scallop training-time PyTorch gradient backpropagation through Rust Datalog provenance semirings contrasted with zero-retrain runtime verification](../images/scallop-provenance-semiring.png)

---

## Reference Implementation Pattern (`scallopy` + PyTorch Autograd)

```python
import torch
import scallopy

# 1. Initialize Rust Datalog context with Differentiable Top-k Proofs provenance semiring
ctx = scallopy.ScallopContext(provenance="difftopkproofs", k=3)
ctx.add_relation("digit_a", (int,), input_mapping=[(i,) for i in range(10)])
ctx.add_relation("digit_b", (int,), input_mapping=[(i,) for i in range(10)])
ctx.add_rule("sum_two(a + b) :- digit_a(a), digit_b(b)")
ctx.add_rule("safe_threshold(s) :- sum_two(s), s <= 12")

# Compile forward relational layer into a batched PyTorch module
reasoner = ctx.forward_function("safe_threshold", output_mapping=[(i,) for i in range(13)], jit=False)

# 2. Upstream neural logits -> softmax probabilities -> differentiable Datalog fixpoint
logits_a = torch.randn((2, 10), requires_grad=True)   # Batch size 2 over digits 0..9
logits_b = torch.randn((2, 10), requires_grad=True)

# Forward Datalog WMC over top-k DNF proofs + backward gradient flow into neural logits
out_probs = reasoner(digit_a=torch.softmax(logits_a, dim=-1), digit_b=torch.softmax(logits_b, dim=-1))
loss = (1.0 - out_probs.sum(dim=-1)).mean()
loss.backward()
```

---

## Multi-Axis Architecture Scorecard

| Evaluation Axis | Scallop (`difftopkproofs` + Rust + `scallopy`) | Exact Probabilistic Logic (`DeepProbLog` SDDs) |
| :--- | :--- | :--- |
| **Kautz Taxonomy Type (1–6)** | **Type 4 (`Neuro:Symbolic → Neuro`)** — relational Datalog rules compile into a differentiable layer guiding neural gradient descent | **Type 4 (`Neuro:Symbolic → Neuro`)** — exact Sentential Decision Diagram WMC differentiating neural predicates |
| **Time / Compute Complexity** | Polynomial Datalog data complexity (depending on rule arity and program structure), with per-tuple provenance size bounded by $O(k)$ and $O(k \log k)$ sorting/merging overhead across relational operations (avoids `#P` blowup) | `#P`-hard exact WMC; worst-case exponential $O(2^{\text{treewidth}})$ SDD compilation |
| **Retraining / Weight-Update Cost** | Designed specifically for **weakly supervised PyTorch training**; rule edits coupled to perception features typically trigger retraining epochs | Expensive per-epoch SDD circuit compilation + gradient updates |
| **CPU / GPU Hardware Footprint** | GPU for upstream PyTorch CNN/Transformer backbones + multi-core CPU for Rust `scallopy` semi-naive Datalog workers | CPU single-thread SDD compiler bottleneck + GPU for PyTorch perception |
| **Typical Inference Latency** | `5–80 ms` per small relational graph (`CLEVR`, `HWF`, `MNIST-Sum`); scales polynomially with relation arity & fact count | Tens of milliseconds on toy domains; seconds to time-outs as ground atoms grow in treewidth |
| **Production Fit & Trade-offs** | SOTA for weakly supervised neuro-symbolic learning (training perception models from distant symbolic targets); requires `.scl` Datalog engineering and tensorized fact tables | Mathematically exact probabilistic marginals when domain size/treewidth is small; intractable on wide enterprise tables |

---

## Engineering Trade-Offs & Limitations

* **Approximation Bias at Small $k$:** Truncating DNF provenance to top-$k$ proofs (`k=3` or `k=5`) yields massive speedups on `CLEVR` and visual scenes, but on problems where thousands of low-probability paths collectively outweigh a single top proof, `difftopkproofs` underestimates total marginal probability relative to exact WMC.
* **Training-Time vs. Transactional-Runtime Boundary:** Scallop's primary superpower is backpropagating $\partial \mathcal{L}/\partial \theta$ through recursive Datalog during model training. When pre-trained extractors and SLMs already exist and operational data resides in million-row PostgreSQL or MariaDB tables, pushing joins to native SQL engines and enforcing runtime preconditions avoids tensorizing relational tables into `.scl` memory.

## Primary References

* Ziyang Li, Jiani Huang, Mayur Naik, *"Scallop: A Language for Neurosymbolic Programming"*, PLDI 2023 (*PACMPL* 7, PLDI, Article 166): https://arxiv.org/abs/2304.04812 (`10.1145/3591280`: https://dl.acm.org/doi/10.1145/3591280)
* Jiani Huang, Ziyang Li, Binghong Chen, Karan Samel, Mayur Naik, Le Song, Xujie Si, *"Scallop: From Probabilistic Deductive Databases to Scalable Differentiable Reasoning"*, NeurIPS 2021: https://proceedings.neurips.cc/paper/2021/hash/d367eef13f90793bd8121e2f675f0dc2-Abstract.html
* Scallop Language & Rust/PyTorch Compiler Repository: https://github.com/scallop-lang/scallop (`MIT`)
