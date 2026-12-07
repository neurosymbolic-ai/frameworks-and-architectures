# Kognitos: Auditable English-as-Code Neuro-Symbolic Process Automation & Deterministic Exception Handling

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[Kognitos](https://www.kognitos.com/)** (commercial Neuro-Symbolic SaaS / enterprise platform founded by Binny Gill) targets back-office finance, supply-chain, and ERP operations. According to vendor documentation, it compiles **controlled natural-language English procedures ("English-as-Code")** into a deterministic workflow execution graph while invoking LLMs for unstructured document extraction and human-in-the-loop conversational exception resolution.

---

## 1. Architectural Mechanics

1. **Controlled English Interpreter (Deterministic Workflow Execution):** Business analysts read and write automations in structured English clauses (`get the invoice's total`, `if the total exceeds $10,000 then request approval from the controller`). Vendor documentation describes separating deterministic workflow execution from neural document extraction and conversational exception handling; because Kognitos is a closed-source proprietary SaaS platform, the internal interpreter implementation cannot be independently verified beyond vendor documentation.
2. **Neuro-Symbolic Exception Airlock (*"Ask Human, Learn Symbolically"*):** When an edge case or unknown document layout violates a deterministic step precondition, Kognitos **halts immediately** rather than guessing (`CP` consistency over `AP` hallucination!), asks a human operator in plain English how to resolve the exception, and records the resolution as a reusable symbolic rule.

---

## 2. Architecture Profile & Production Trade-Offs

| Axis | Technical Assessment |
| :--- | :--- |
| **Kautz Taxonomy Role** | **Type 3 / Type 6 (`Symbolic[Neuro]`)** — deterministic English-grammar interpreter calling neural extractors at leaf steps |
| **Where It Excels** | Auditable `RPA`-replacement workflows (three-way PO/invoice matching, claims processing) operated directly by business/finance teams |
| **Trade-Offs** | Closed-source proprietary platform running primarily as an **AWS-hosted cloud SaaS** (SOC 2 Type II / HIPAA); custom enterprise deployment topologies (e.g., dedicated VPC) require direct enterprise engagement, while strict air-gapped or self-hosted deployments require on-premise stacks such as [`Embabel`](../jvm-and-enterprise-java/embabel-agent-goap.md) or [`YPipe`](../jvm-and-enterprise-java/ypipe-manifold-platform.md) |
| **Reference** | [`kognitos.com`](https://www.kognitos.com/) · Proprietary Enterprise Platform |
