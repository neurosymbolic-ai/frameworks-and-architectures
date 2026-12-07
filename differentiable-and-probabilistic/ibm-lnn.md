# IBM Logical Neural Networks (`IBM/LNN`): Bidirectional `[L, U]` Truth-Bound Neurons & Open-World Contradiction Proofs

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[IBM Logical Neural Networks (`IBM/LNN`)](https://github.com/IBM/LNN)** (`Apache-2.0`, IBM Research — Riegel et al., 2020) constructs a **1-to-1 syntax-isomorphic neural graph** where every neuron *is* an explicit logical proposition or connective (`AND`, `OR`, `IMPLIES`, `FORALL`) maintaining **open-world lower and upper truth bounds $[L, U] \subseteq [0, 1]$**. Unlike black-box MLPs trained with soft regularizers, every weight and activation in an `LNN` remains human-interpretable logic.

![IBM LNN bidirectional interval neurons contrasted with LTNtorch and runtime verifiers](../images/ltntorch-ibm-lnn-real-logic.png)

---

## 1. Architectural Mechanics

1. **Epistemic Interval Semantics (`[L, U]`):** Cleanly distinguishes **True** ($[\alpha, 1]$), **False** ($[0, 1-\alpha]$), **Open-World Unknown** ($[0, 1]$ — critical when facts are missing!), and **Classical Contradiction** ($L > U$ — immediately flagging conflicting knowledge-base rules or inputs!).
2. **Omnidirectional (Upward + Downward) Inference:** Propagates tight weighted Łukasiewicz bounds **upward** from leaves to formula roots (*modus ponens*) AND **downward** from formula truth assertions back to leaf literals (*modus tollens* & abduction) until mathematical fixpoint convergence.
3. **Constrained Rule-Weight Learning:** Optimizes per-operand importance weights via PyTorch while penalizing logical contradiction $\max(0, L - U)$ and preserving logical gate monotonicity constraints (e.g., an `AND` neuron cannot turn into an `OR` neuron during gradient descent).

---

## 2. Python Reference Blueprint (`IBM LNN` Omnidirectional Deduction)

```python
from lnn import Model, Predicate, Variable, And, Implies, Forall, Fact

model = Model()
x = Variable("x")
HighFever, ElevatedCRP, SepsisAlert = Predicate("HighFever"), Predicate("ElevatedCRP"), Predicate("SepsisAlert")

rule = Forall(x, Implies(And(HighFever(x), ElevatedCRP(x)), SepsisAlert(x)))
model.add_knowledge(HighFever, ElevatedCRP, SepsisAlert, rule)
model.add_data({
    HighFever: {"patient_1": Fact.TRUE},
    SepsisAlert: {"patient_1": Fact.FALSE},  # Observed negative outcome -> downward modus tollens!
})

model.infer()  # Tightens ElevatedCRP("patient_1") truth-interval bounds toward Fact.FALSE (e.g., [0.0, 0.0] / [0, 1 - alpha]) via downward propagation!
model.print()
```

---

## 3. Complexity & Production Trade-Offs

| Axis | Technical Assessment |
| :--- | :--- |
| **Kautz Type & Complexity** | **Type 5 (`Neuro_{Symbolic}`)** · $O(T_{\text{fix}} \cdot |E_{\text{syntax}}| \cdot B_{\text{ground}})$ bidirectional bound tightening over grounded tables |
| **Where It Excels** | Open-world knowledge bases with incomplete evidence (`[0, 1]`), explicit contradiction localization ($L > U$), and learning calibrated trust weights across noisy rule sources |
| **Trade-Offs** | First-order relational join grounding in Python memory limits throughput on large multi-million-row enterprise SQL tables |
| **References & Repo** | Riegel et al., *Logical Neural Networks* (2020) ([`arXiv:2006.13155`](https://arxiv.org/abs/2006.13155)) · [`IBM/LNN`](https://github.com/IBM/LNN) (`Apache-2.0`) |
