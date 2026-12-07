# DeepProbLog (`ML-KULeuven/deepproblog`): Neural Predicates & Exact `SDD` Weighted Model Counting

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[DeepProbLog](https://github.com/ML-KULeuven/deepproblog)** (`Apache-2.0`, KU Leuven — Manhaeve, Dumančić, Kimmig, Demeester & De Raedt, *NeurIPS* 2018) is the foundational **Kautz Type 4 (`Neuro:Symbolic → Neuro`)** probabilistic logic programming framework. It extends `ProbLog 2` with **neural predicates** (`nn(...)`), compiling grounded Prolog proofs into **Sentential Decision Diagrams (`SDDs`)** so exact probabilistic query gradients ($\partial P(q)/\partial \theta$) backpropagate cleanly into PyTorch perception networks without Monte Carlo sampling variance.

![DeepProbLog SDDs compared against NeurASP stable models and PyReason temporal graphs](../images/deepproblog-pyreason-neurasp-spectrum.png)

---

## 1. Architectural Mechanics

1. **Neural Predicates (`nn/4`):** Connects any PyTorch module (e.g., an image classifier or span scorer) directly to a Prolog predicate `nn(mnist_net, [ImgTensor], Digit, [0,1,2,3,4,5,6,7,8,9]) :: digit(ImgTensor, Digit).`, where softmax probabilities parameterize a mutually exclusive probabilistic **Annotated Disjunction (`AD`)**.
2. **Knowledge Compilation to Canonical `SDDs`:** Given a logical query $q$, `ProbLog` grounds the relevant SLD resolution proof trees and compiles the resulting propositional Boolean formula into a canonical **Sentential Decision Diagram (`SDD`)** (Darwiche, *IJCAI* 2011).
3. **Semiring Weighted Model Counting (`WMC`):** Evaluating both $P(q)$ and exact partial derivatives $\nabla_\theta P(q)$ reduces to a single bottom-up pass over the `SDD` using the **gradient semiring** in time linear in the compiled circuit size $O(|\text{SDD}|)$.

---

## 2. Reference `DeepProbLog` Specification

```prolog
% Neural predicate binding a PyTorch CNN softmax output to logical Digit atoms
nn(mnist_net, [ImgX], Digit, [0,1,2,3,4,5,6,7,8,9]) :: digit(ImgX, Digit).

% Pure Prolog multi-digit arithmetic rules over arbitrary-length image lists
number([], Result, Result).
number([H|T], Acc, Result) :-
    digit(H, Nr),
    Acc2 is Nr + 10 * Acc,
    number(T, Acc2, Result).

multi_addition(X, Y, Z) :-
    number(X, 0, NX),
    number(Y, 0, NY),
    Z is NX + NY.
```

---

## 3. Complexity & Production Trade-Offs

| Axis | Technical Assessment |
| :--- | :--- |
| **Kautz Type & Complexity** | **Type 4 (`Neuro:Symbolic → Neuro`)** · Exact `WMC` is **`#P`-hard** in the worst case ($O(2^{\text{treewidth}})$ during `SDD` compilation) |
| **Where It Excels** | Mathematically exact weakly-supervised learning when labels exist only for downstream logical consequences (e.g., sum of digits, path validity) rather than individual perception inputs |
| **Scaling Bottleneck** | `SDD` compilation scales exponentially in primal/vtree treewidth rather than raw variable count alone (hitting walls quickly on densely correlated ground graphs); use [`Scallop`](scallop.md) (`top-k` proofs) or [`NeuPSL`](neupsl.md) (convex ADMM) for larger relational graphs |
| **References & Repo** | Manhaeve et al., *NeurIPS* 2018 ([`arXiv:1805.10872`](https://arxiv.org/abs/1805.10872)) · [`ML-KULeuven/deepproblog`](https://github.com/ML-KULeuven/deepproblog) (`Apache-2.0`) |
