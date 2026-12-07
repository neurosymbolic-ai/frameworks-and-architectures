# DomiKnowS (`HLR/DomiKnowS`): Declarative Graph-Constraint Compilation & Integer Linear Programming (`ILP`) Inference

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[DomiKnowS](https://github.com/HLR/DomiKnowS)** (`MIT`, Michigan State University / IHMC Heterogeneous Learning & Reasoning Lab — Rajaby Faghihi, Guo, Uszok, Raisi, Nafar & Kordjamshidi, *EMNLP* 2021) is a **declarative Python Neuro-Symbolic modeling framework** (`Kautz Type 3 / Type 4`). It separates **domain ontology & logical constraint declaration** (`Concept`, `Relation`, `ifL`, `andL`, `exactL`, `atLeastL`) from PyTorch sensor architectures, compiling the declared rules into both **training-time Primal-Dual / Semantic Loss** AND **test-time exact Integer Linear Programming (`ILP` via Gurobi)** so test-time outputs satisfy all declared constraints whenever the `ILP` instance is feasible and solved to optimality.

---

## 1. Architectural Mechanics

1. **Ontology-First Concept Graph:** Developers declare `Graph`, `Concept` hierarchies (`is_a`), and `has_a` relational links in clean Python before binding PyTorch `ReaderSensor` and `ModuleLearner` tensors.
2. **Dual Compilation (Soft Training + Crisp `ILP` Test-Time Decoding):** Unlike [`LTNtorch`](ltntorch.md) (which only regularizes training weights), `DomiKnowS` solves an **Integer Linear Program (`ILP`)** over neural log-probabilities at inference time:
   $$\hat{y} = \arg\max_{y \in \{0,1\}^n} \sum_i s_i(x)\, y_i \quad \text{subject to} \quad A_{\text{logic}}\, y \le b_{\text{logic}}$$
   guaranteeing that every predicted entity/relation tuple obeys all hard taxonomic, mutual-exclusion, and cardinality rules!

---

## 2. Python Reference Blueprint (`DomiKnowS` Declarative Ontology + `ILP`)

```python
from domiknows.graph import Graph, Concept
from domiknows.graph.logicalConstrain import ifL, andL, nandL

with Graph("clinical_ie") as graph:
    Span = Concept(name="span")
    Drug = Span(name="drug")
    Dosage = Span(name="dosage")
    Condition = Span(name="condition")

    # Mutual exclusion: a text span cannot simultaneously be a Drug and a Condition
    nandL(Drug, Condition)

    HasDosage = Concept(name="has_dosage")
    arg_d, arg_m = HasDosage.has_a(arg1=Drug, arg2=Dosage)
    # Typing implication: if HasDosage(x, y) holds, x MUST be Drug and y MUST be Dosage
    ifL(HasDosage("r"), andL(Drug(path=("r", arg_d)), Dosage(path=("r", arg_m))))
```

---

## 3. Complexity & Production Trade-Offs

| Axis | Technical Assessment |
| :--- | :--- |
| **Kautz Type & Complexity** | **Type 3 / Type 4** · Differentiable Primal-Dual/T-Norm training + `NP`-hard `ILP` MAP decoding per sentence/instance |
| **Where It Excels** | Structured NLP information extraction, visual relation detection, and spatial reasoning where hard test-time constraint satisfaction (when the `ILP` is feasible and solved to optimality) is required |
| **Trade-Offs** | Relies on `Gurobi` (`gurobipy`, commercial license required beyond restricted/academic tiers) as its `ILP` solver (`scipy` is in `requirements.txt`; no `MiniSat` or `PuLP` backend) |
| **References & Repo** | Rajaby Faghihi et al., *EMNLP Demo* 2021 ([`arXiv:2108.12370`](https://arxiv.org/abs/2108.12370)) · [`HLR/DomiKnowS`](https://github.com/HLR/DomiKnowS) (`MIT`) |
