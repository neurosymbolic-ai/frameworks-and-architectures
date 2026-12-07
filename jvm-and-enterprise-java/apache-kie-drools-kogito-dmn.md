# Apache KIE (`Drools`, `Kogito` & `OMG DMN`): JVM Production Rules & Decision Tables for Auditable AI

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[Apache KIE (incubating)](https://kie.apache.org/)** (`Drools`, `jBPM`, `SonataFlow` / `Kogito`, `Apache-2.0`) is a **pure symbolic** enterprise JVM standard for **forward/backward-chaining production rule inference (`Phreak` algorithm)** and **OMG `DMN` (*Decision Model and Notation* — `FEEL` expression language)** tabular decision verification. It contains **no native neural or LLM component out of the box**; when coupled externally with an LLM or neural extractor via [`Spring AI`](spring-ai.md), [`LangChain4j`](langchain4j-and-quarkus.md), or [`YPipe`](ypipe-manifold-platform.md) in a `Type 2` / `Type 3` (`Neuro | Symbolic` / `LLM-Modulo`) pipeline, `Drools` + `DMN` acts as a **deterministic symbolic compliance firewall** across banking underwriting, insurance claims triage, and clinical decision support (noting that rule outputs still depend on upstream extraction accuracy).

---

## 1. Architectural Mechanics

1. **Lazy `Phreak` Set-Oriented Rule Evaluation:** Evolves Charles Forgy's `Rete` network with lazy segment/rule-network evaluation, pruning inactive rule paths and supporting millisecond stateful (`insert` / `modify` / `delete` with **Truth Maintenance `insertLogical`!**) and stateless decision sessions on the JVM.
2. **OMG `DMN` (`FEEL`) Standard for Non-Programmer Rule Auditing:** Compliance officers and actuaries inspect visual `DMN` hit-policy decision tables (`UNIQUE`, `FIRST`, `COLLECT`) directly—eliminating opaque prompt instructions while compiling down to type-safe JVM bytecode.
3. **Built-In Logical Truth Maintenance (`insertLogical`):** When a supporting fact is retracted from Working Memory (`KieSession`), `Drools` **automatically retracts** all downstream conclusions derived via `insertLogical(...)`—providing native JVM truth maintenance against "Zombie Context"!

---

## 2. Idiomatic `DRL` + Java 21 Neuro-Symbolic Gate

```drools
// rules/loan_airlock.drl — Executed in <1 ms after neural entity extraction
package com.example.compliance;

rule "Block High-DTI Uncollateralized Approval"
when
    $app : LoanApplication( debtToIncomeRatio > 0.43, collateralVerified == false )
then
    insertLogical( new PolicyViolation($app.getId(), "EU_CREDIT_DIRECTIVE_DTI_EXCEEDED") );
end
```

```java
// Stateful KieSession gating an LLM's proposed loan decision
kieSession.insert(extractedLoanApplication);
kieSession.fireAllRules();
var violations = kieSession.getObjects(o -> o instanceof PolicyViolation);
if (!violations.isEmpty()) {
    // Application-level rejection response (GuardResult is user code, not an org.kie.api.* class)
    return GuardResult.rejectWithProof(violations);
}
```

---

## 3. Architecture Profile & Production Trade-Offs

| Dimension | Specification & Engineering Trade-Off |
| :--- | :--- |
| **Kautz Taxonomy Role** | **Pure Symbolic Engine $\rightarrow$ Type 2 / Type 3 (`Neuro \| Symbolic` / `LLM-Modulo`) Verifier** when coupled externally with an LLM or neural extractor (`insertLogical` truth maintenance + `DMN` compliance tables) |
| **Key Strength** | Battle-tested across Fortune 500 banks/insurers; native `insertLogical` JTMS contraction; `DMN` standard readable by legal/compliance auditors (`EU AI Act` Art. 12–14) |
| **Trade-Offs** | No native neural/LLM component; forward-chaining rules evaluate existing combinations rather than solving open-ended combinatorial math/SAT puzzles (pair with [`Timefold`](timefold-solver.md) or `Z3` for optimization/SMT) |
| **Repositories & License** | [`apache/incubator-kie-drools`](https://github.com/apache/incubator-kie-drools) · [`apache/incubator-kie-kogito-runtimes`](https://github.com/apache/incubator-kie-kogito-runtimes) · [`apache/incubator-kie-tools`](https://github.com/apache/incubator-kie-tools) (`Apache KIE (incubating)`, `Apache-2.0`, `Java 17+`) |
