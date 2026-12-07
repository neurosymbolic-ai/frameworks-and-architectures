# AWS Bedrock Automated Reasoning Checks: Auto-Formalization Into SMT Logic & Mathematical Policy Proofs

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[Amazon Bedrock Automated Reasoning Checks](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-automated-reasoning-checks.html)** (developed by AWS's formal verification group led by Byron Cook et al.) is a managed neuro-symbolic cloud guardrail service (**Kautz Type 3 / Type 6**)—combining neural/LLM translation of natural-language policies and responses into formal logic with an internal SMT solver verification layer inside Amazon Bedrock Guardrails to classify whether an LLM's natural-language response is **`VALID`**, **`INVALID`**, **`SATISFIABLE` (missing premises)**, **`IMPOSSIBLE`**, or **`TRANSLATION_AMBIGUOUS`** with respect to an explicit formal policy.

---

## 1. Architectural Mechanics

1. **Design-Time Policy Auto-Formalization (`PDF/Policy -> Typed SMT Schema`):** Translates HR, insurance, financial, or regulatory handbooks offline into an explicit **Automated Reasoning Policy** consisting of typed `Variables`, enumerated `Types`, and First-Order / Linear-Arithmetic `Rules` reviewed by human domain stewards.
2. **Runtime Bi-Directional Translation + `SMT` Verification:** At inference time, translates user premises $\Gamma_{\text{user}}$ and LLM claims $\phi_{\text{LLM}}$ from natural language into formal logic and invokes an internal **SMT solver** to test entailment ($\Gamma_{\text{policy}} \cup \Gamma_{\text{user}} \models \phi_{\text{LLM}}$) and refutation ($\Gamma_{\text{policy}} \cup \Gamma_{\text{user}} \models \neg\phi_{\text{LLM}}$). Because an **`INVALID`** finding means $\Gamma_{\text{policy}} \cup \Gamma_{\text{user}} \cup \{\phi_{\text{LLM}}\}$ is unsatisfiable (`UNSAT`, so no satisfying model or counterexample variable assignment exists), Bedrock returns structured `AutomatedReasoningCheck` findings—such as `contradictingRules`, `supportingRules`, `premises`, and `claims` (or `TRANSLATION_AMBIGUOUS` when natural language cannot be unambiguously formalized)—rather than raw minimal `UNSAT` cores or solver assignments.

---

## 2. Architecture Profile & Production Trade-Offs

| Axis | Technical Assessment |
| :--- | :--- |
| **Kautz Taxonomy Role** | **Type 3 / Type 6 (`Neuro → SMT Verification / Structured Findings → Neuro`)** |
| **Where It Excels** | AWS-native regulated customer-service and policy Q&A requiring formal `VALID`/`INVALID` verification findings instead of probabilistic guardrail classifiers |
| **Trade-Offs** | Requires sending prompts, documents, and policy logic to **AWS cloud regions** (incompatible with strict air-gapped / sovereign on-premise enclaves; on-prem teams pair local [`Z3` / `cvc5`](https://github.com/neurosymbolic-ai/symbolic-ai-engines), [`Drools`](../jvm-and-enterprise-java/apache-kie-drools-kogito-dmn.md), or [`YPipe`](../jvm-and-enterprise-java/ypipe-manifold-platform.md)) |
| **Reference** | [AWS Bedrock Automated Reasoning Documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-automated-reasoning-checks.html) · Managed Cloud Service |
