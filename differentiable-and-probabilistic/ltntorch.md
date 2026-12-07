# LTNtorch (`tommasocarraro/LTNtorch`): Logic Tensor Networks & Differentiable Fuzzy Real Logic in PyTorch

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[LTNtorch](https://github.com/tommasocarraro/LTNtorch)** (`MIT`, Tommaso Carraro's PyTorch implementation of **Logic Tensor Networks**, originally introduced in TensorFlow by Badreddine, d'Avila Garcez, Serafini & Spranger, *Artificial Intelligence* 2022) is the canonical **Kautz Type 5 (`Neuro_{Symbolic}`)** PyTorch library. It compiles First-Order Logic (`FOL`) constants, functions, predicates, connectives ($\wedge, \vee, \neg, \rightarrow$), and quantifiers ($\forall, \exists$) directly into differentiable **Real Logic** tensor operations so unlabeled data batches can be regularized by domain axioms during gradient descent.

![LTNtorch Real Logic tensor grounding architecture](../images/ltntorch-ibm-lnn-real-logic.png)

---

## 1. Architectural Mechanics

1. **Real Logic ($\mathcal{G}$) Tensor Grounding:** Constants ground to feature vectors in $\mathbb{R}^d$, functions ground to PyTorch tensor maps, and predicates $P(x, y)$ ground to `torch.nn.Module` neural networks returning fuzzy truth degrees in $[0, 1]$.
2. **Gradient-Stable Fuzzy Connectives & `pMean` Quantifiers:** Replaces vanishing-gradient Gödel `min`/`max` ops with smooth **Product Real Logic** connectives (`Reichenbach` implication, `Product` t-norm) and generalized-mean aggregators (`AggregPMeanError` for $\forall$, `AggregPMean` for $\exists$).
3. **Knowledge-Base Satisfiability Loss (`1 - SatAgg`):** Aggregates all domain axioms $\phi_1, \dots, \phi_m$ via `SatAgg` so standard `Adam` optimization trains neural predicates to jointly fit labeled examples and satisfy universal domain rules.

---

## 2. PyTorch Reference Blueprint (`LTNtorch` Universal Axiom Loss)

```python
import torch
import torch.nn as nn
import ltn

class SafeDoseMLP(nn.Module):
    def __init__(self, dim: int = 8):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(dim * 2, 16), nn.ELU(), nn.Linear(16, 1), nn.Sigmoid())
    def forward(self, patient_x: torch.Tensor, drug_y: torch.Tensor) -> torch.Tensor:
        return self.net(torch.cat([patient_x, drug_y], dim=-1)).squeeze(dim=-1)

SafeToPrescribe = ltn.Predicate(SafeDoseMLP(dim=8))
Not = ltn.Connective(ltn.fuzzy_ops.NotStandard())
Forall = ltn.Quantifier(ltn.fuzzy_ops.AggregPMeanError(p=2), quantifier="f")
SatAgg = ltn.fuzzy_ops.SatAgg()

renal_patients = ltn.Variable("renal_patients", torch.randn(32, 8))
nephrotoxic_drug = ltn.Constant(torch.randn(8), trainable=False)
loss = 1.0 - SatAgg(Forall(renal_patients, Not(SafeToPrescribe(renal_patients, nephrotoxic_drug))))
loss.backward()
```

---

## 3. Complexity & Production Trade-Offs

| Axis | Technical Assessment |
| :--- | :--- |
| **Kautz Type & Complexity** | **Type 5 (`Neuro_{Symbolic}`)** · Informally scales as $O(N^k \cdot C_{\text{MLP}})$ across a Cartesian tensor grid of $k$ nested quantified variables (grounding cost estimate, not a formal theorem) |
| **Where It Excels** | Semi-supervised relational classification, part-of-whole computer vision ontologies (`Pascal-Part`), and embedding prior domain laws when labeled training samples are scarce |
| **Critical Production Caveat** | **Training-time soft regularization $\neq$ test-time hard safety!** Because axioms are compiled into training loss rather than enforced by a test-time crisp solver, an OOD input can still violate the rule unless gated by a runtime symbolic critic |
| **References & Repo** | Badreddine et al., *Artificial Intelligence* 303 (2022) ([`arXiv:2012.13635`](https://arxiv.org/abs/2012.13635), foundational TensorFlow LTN) · [`tommasocarraro/LTNtorch`](https://github.com/tommasocarraro/LTNtorch) (`MIT`, PyTorch implementation by Tommaso Carraro) |
