# Kognitos: Auditable English-as-Code Neuro-Symbolic Process Automation & Deterministic Exception Handling

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[Kognitos](https://www.kognitos.com/)** (commercial Neuro-Symbolic SaaS / enterprise platform founded by Binny Gill) targets back-office finance, supply-chain, and ERP operations by compiling **controlled natural-language English procedures ("English-as-Code")** into a **deterministic, line-by-line auditable symbolic execution graph**, invoking LLMs strictly for unstructured document extraction and bounded conversational exception resolution.

---

## 1. Architectural Mechanics

1. **Controlled English Interpreter (Symbolic Execution Core):** Business analysts read and write automations in structured English clauses (`get the invoice's total`, `if the total exceeds $10,000 then request approval from the controller`) backed by a deterministic grammar and typed runtime state—zero hidden Python `ReAct` improvisation.
2. **Neuro-Symbolic Exception Airlock (*"Ask Human, Learn Symbolically"*):** When an edge case or unknown document layout violates a deterministic step precondition, Kognitos **halts immediately** rather than guessing (`CP` consistency over `AP` hallucination!), asks a human operator in plain English how to resolve the exception, and records the resolution as a reusable symbolic rule.

---

## 2. Architecture Profile & Production Trade-Offs

| Axis | Technical Assessment |
| :--- | :--- |
| **Kautz Taxonomy Role** | **Type 3 / Type 6 (`Symbolic[Neuro]`)** — deterministic English-grammar interpreter calling neural extractors at leaf steps |
| **Where It Excels** | Auditable `RPA`-replacement workflows (three-way PO/invoice matching, claims processing) operated directly by business/finance teams |
| **Trade-Offs** | Proprietary cloud/enterprise SaaS platform (not open-source; organizations requiring air-gapped sovereign laptop/on-prem execution use open/on-prem stacks such as [`YPipe`](../jvm-and-enterprise-java/ypipe-manifold-platform.md) or [`Embabel`](../jvm-and-enterprise-java/embabel-agent-goap.md)) |
| **Reference** | [`kognitos.com`](https://www.kognitos.com/) · Proprietary Enterprise Platform |
