# LTNtorch & IBM LNN: Differentiable Real Logic vs. Weighted Open-World Truth-Bound Neurons

[← `Frameworks & Architectures` Master List](../README.md) · [📊 Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Embedding First-Order Logic (FOL) directly inside PyTorch computation graphs represents **Kautz Type 5 (`Neuro_{Symbolic}`)** neuro-symbolic integration: logical connectives and quantifiers become continuous, differentiable operators over tensors or neurons. Two landmark open-source frameworks exemplify contrasting mathematical formulations of this paradigm: **[LTNtorch](https://github.com/tommasocarraro/LTNtorch)** (implementing **Logic Tensor Networks**, [Badreddine et al., *Artificial Intelligence* 2022](https://arxiv.org/abs/2012.13635)) and **[IBM Logical Neural Networks (`IBM/LNN`)](https://github.com/IBM/LNN)** ([Riegel et al., 2020](https://arxiv.org/abs/2006.13155)).

---

## Architectural Mechanics

### 1. LTNtorch: Grounding First-Order Logic in Differentiable Real Logic
Logic Tensor Networks replace discrete `{0, 1}` Boolean interpretation with **Real Logic** ($\mathcal{G}$):
* **Tensor Grounding:** Logical constants map to points in $\mathbb{R}^d$, functions map to tensor transformations, and $m$-ary predicates $P(x_1, \dots, x_m)$ map to PyTorch `nn.Module` networks outputting truth degrees in $[0, 1]$.
* **Fuzzy T-Norms & Generalized Mean Quantifiers:** Connectives ($\wedge, \vee, \neg, \rightarrow$) compile into differentiable fuzzy t-norms (Product, Łukasiewicz, or Gödel—carefully smoothed for stable gradients), while universal ($\forall$) and existential ($\exists$) quantifiers aggregate over variable domains via generalized means such as `pMeanError` ($1 - (\frac{1}{N}\sum (1 - x_i)^p)^{1/p}$) and `pMean`.
* **Satisfiability Loss (`1 - SatAgg`):** Knowledge-base axioms $\phi_1, \dots, \phi_K$ aggregate into a scalar satisfaction score; gradient descent minimizes $\mathcal{L} = 1 - \text{SatAgg}(\mathcal{G}(\phi_1), \dots, \mathcal{G}(\phi_K))$, regularizing semi-supervised classifiers even on unlabeled batches.

### 2. IBM LNN: 1-to-1 Weighted Neurons With Open-World `[L, U]` Bounds
Rather than compiling formulas into an opaque scalar loss over black-box MLPs, `IBM/LNN` constructs a sparse neural graph isomorphic (`1-to-1`) to the logical syntax tree:
* **Interval Epistemic Semantics (`[L, U]`):** Every proposition and connective node maintains lower and upper truth bounds $[L, U] \subseteq [0, 1]$, cleanly distinguishing **True** ($[\alpha, 1]$), **False** ($[0, 1-\alpha]$), **Unknown / Open-World** ($[0, 1]$), and **Classical Contradiction** ($L > U$).
* **Omnidirectional Inference:** Weighted Łukasiewicz activation functions propagate tight bounds **upward** (syntax-tree evaluation, e.g., modus ponens) and **downward** via functional inverses (e.g., deriving $\neg A$ from $A \rightarrow B$ and $\neg B$ via modus tollens) until fixpoint convergence, while minimizing contradiction loss alongside rule-weight updates.

![Embedded logic-in-weights PyTorch graphs in LTNtorch and IBM LNN contrasted with modular separation-of-concerns runtime verification](../images/ltntorch-ibm-lnn-real-logic.png)

---

## Reference Implementation Pattern (`LTNtorch` Real Logic & `IBM LNN` Bounds)

```python
import torch
import torch.nn as nn
import ltn

# --- Part A: LTNtorch Differentiable Real Logic Axiom Regularization ---
class ContraindicationNet(nn.Module):
    def __init__(self, dim: int = 8):
        super().__init__()
        self.mlp = nn.Sequential(nn.Linear(dim * 2, 16), nn.ELU(), nn.Linear(16, 1), nn.Sigmoid())

    def forward(self, patient_vec: torch.Tensor, drug_vec: torch.Tensor) -> torch.Tensor:
        return self.mlp(torch.cat([patient_vec, drug_vec], dim=-1))

SafeToPrescribe = ltn.Predicate(ContraindicationNet(dim=8))
Not = ltn.Connective(ltn.fuzzy_ops.NotStandard())
Implies = ltn.Connective(ltn.fuzzy_ops.ImpliesReichenbach())
Forall = ltn.Quantifier(ltn.fuzzy_ops.AggregPMeanError(p=2), quantifier="f")
SatAgg = ltn.fuzzy_ops.SatAgg()

patients = ltn.Variable("patients", torch.randn(16, 8))
renal_risk_drug = ltn.Constant(torch.randn(8), trainable=False)
# Universal axiom: Forall p, high_renal_flag(p) -> ~SafeToPrescribe(p, renal_risk_drug)
axiom_sat = Forall(patients, Not(SafeToPrescribe(patients, renal_risk_drug)))
loss = 1.0 - SatAgg(axiom_sat)
loss.backward()
```

---

## Multi-Axis Architecture Scorecard

| Evaluation Axis | LTNtorch (`Real Logic` in PyTorch) | IBM LNN (`[L, U]` Interval Logic Graph) | Modular Symbolic Runtime Baseline |
| :--- | :--- | :--- | :--- |
| **Kautz Taxonomy Type (1–6)** | **Type 5 (`Neuro_{Symbolic}`)** — FOL axioms compiled into fuzzy differentiable loss (`1 - SatAgg`) over PyTorch `nn.Module` predicates | **Type 5 / Type 4** — `1-to-1` logical neurons propagating `[L, U]` intervals upward/downward with learnable clause weights | **Type 3 / Type 6 (`Neuro ⇄ Symbolic`)** — strict Separation of Concerns between frozen neural models and crisp runtime constraint solvers |
| **Time / Compute Complexity** | $O(N^k \cdot C_{\text{MLP}})$ Cartesian tensor grounding across $k$ nested quantified variables ($\forall x_1 \dots \forall x_k$) | $O(T_{\text{fix}} \cdot \|E_{\text{syntax}}\| \cdot B_{\text{ground}})$ upward/downward pass over grounded variable bindings | $O(1)$ [`22.0 ms` span grounding](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor) + $O(\log N)$ indexed SQL join + crisp Boolean/3-valued rule evaluation |
| **Retraining / Weight-Update Cost** | **Tightly coupled to training**: changing domain axioms requires modifying loss terms and retraining predicate `nn.Module` weights | Inference-only mode supports instant rule edits; weighted rule learning requires PyTorch contradiction-loss optimization | **Zero-retrain**; policy rules, ontologies, and SQL schemas update immediately without gradient steps |
| **CPU / GPU Hardware Footprint** | GPU strongly recommended due to $O(N^k)$ intermediate quantifier tensor grids | CPU or GPU PyTorch runtime; memory scales rapidly with first-order grounding table width | Commodity CPU (`15–250 W`) running frozen `800M–32B` models + Zero-ETL relational engines |
| **Typical Inference Latency** | `< 10 ms` per forward predicate call once trained (rules are baked into weights, *not* strictly enforced at test time!) | `10–500 ms` upward/downward bound-tightening fixpoint on small-to-medium knowledge bases | Sub-second crisp symbolic precondition & fact verification (`YPipe Manifold Engine`, [`BFCL V4`](https://gorilla.cs.berkeley.edu/leaderboard.html)) |
| **Production Fit & Trade-offs** | Excellent for semi-supervised learning under prior domain constraints when labeled data is scarce; soft `[0, 1]` training loss does **not** guarantee `0%` test-time constraint violation | Excellent for open-world epistemic inference (`[0, 1]` unknown vs. `L > U` contradiction) and explainable rule weights; $O(N^k)$ grounding limits scale on large SQL tables | Required for regulated compliance gates where rules must hold with `100%` binary certainty at test time and change without retraining |

---

## Engineering Trade-Offs & Limitations

* **Soft Regularization vs. Hard Test-Time Guarantees:** A critical distinction in `LTNtorch` is that FOL axioms act as *training-time soft regularizers* (`SatAgg` $\rightarrow 1$). At inference time, the trained MLP can still output `0.82` on an out-of-distribution input that violates a hard domain invariant—making post-inference crisp verification mandatory in safety-critical deployments.
* **$O(N^k)$ Cartesian Grounding Memory Wall:** Evaluating a 3-variable axiom $\forall x \forall y \forall z \, \phi(x, y, z)$ over $N = 10,000$ entities materializes $10^{12}$ tensor combinations in RAM unless aggressively subsampled into mini-batches, whereas relational B-tree indexes evaluate sparse joins in $O(N \log N)$.

## Primary References

* Samy Badreddine, Artur d'Avila Garcez, Luciano Serafini, Michael Spranger, *"Logic Tensor Networks"*, *Artificial Intelligence* 303, 103649 (2022): https://arxiv.org/abs/2012.13635
* Tommaso Carraro — **LTNtorch** PyTorch Implementation: https://github.com/tommasocarraro/LTNtorch
* Ryan Riegel et al. (IBM Research), *"Logical Neural Networks"*, 2020: https://arxiv.org/abs/2006.13155
* IBM Research — `IBM/LNN` Official Repository: https://github.com/IBM/LNN
