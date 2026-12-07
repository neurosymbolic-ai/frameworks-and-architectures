# LangChain4j & Quarkus LangChain4j: Declarative JVM `@AiService` Interfaces, `OutputGuardrail` Critics & GraalVM Native Agents

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[LangChain4j](https://github.com/langchain4j/langchain4j)** (`Apache-2.0`, created by Dmytro Liubarskyi & community, with Red Hat / IBM leading **[Quarkus LangChain4j](https://github.com/quarkiverse/quarkus-langchain4j)**) is a flagship Java-native LLM & agent library designed from the ground up for **compile-time type safety**, **declarative `@AiService` Java interfaces**, and **first-class `InputGuardrail` / `OutputGuardrail` verification pipelines**.

---

## 1. Architectural Mechanics & Neuro-Symbolic Integration

1. **Declarative `@AiService` Proxies Over Java `interface` Contracts:** Rather than untyped Python dictionaries (`dict[str, Any]`), developers declare plain Java interfaces returning Java `record` types, `enum` classifications, or `boolean` predicates; Quarkus generates bytecode at build time (`0` reflection overhead, `GraalVM` native-image ready).
2. **`OutputGuardrail` Closed-Loop `reprompt(...)` (`LLM-Modulo` Native Hook):** `LangChain4j` includes a dedicated `OutputGuardrail` contract returning `OutputGuardrailResult.success()`, `fatal(...)`, or **`reprompt(message, repromptPrompt)`**. Plugging a deterministic [`Timefold`](timefold-solver.md) constraint check, [`Drools`](apache-kie-drools-kogito-dmn.md) rule session, or [`Z3`](https://github.com/Z3Prover/z3) SMT check into `OutputGuardrail.validate(...)` turns any `@AiService` into a closed-loop **Generate-Test-Critique** unit!
3. **Quarkus Ecosystem Synergy (`Red Hat` Stack):** Integrates directly in-process with `Timefold Solver`, `Apache KIE Drools / Kogito`, and `Hibernate ORM Panache` inside `< 60 ms`-startup Kubernetes containers.

---

## 2. Idiomatic Java 21 Blueprint (`LangChain4j` `OutputGuardrail` + Symbolic Verifier)

```java
import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.guardrail.OutputGuardrail;
import dev.langchain4j.guardrail.OutputGuardrailResult;
import dev.langchain4j.service.SystemMessage;
import dev.langchain4j.service.UserMessage;
import dev.langchain4j.service.guardrail.OutputGuardrails;

public record DosagePlan(String atcDrugCode, double dailyDoseMg, int patientEgfr) {}

public class RenalContraindicationGuardrail implements OutputGuardrail {
    @Override
    public OutputGuardrailResult validate(AiMessage responseFromLLM) {
        DosagePlan plan = parseTypedJson(responseFromLLM.text());
        // Deterministic WHO ATC + renal threshold symbolic invariant
        if ("A10BA02".equals(plan.atcDrugCode()) && plan.patientEgfr() < 30 && plan.dailyDoseMg() > 0) {
            return reprompt(
                "Metformin (A10BA02) contraindicated at eGFR < 30 mL/min.",
                "SYMBOLIC_VIOLATION: Patient eGFR=" + plan.patientEgfr()
                + " (<30). Propose an alternative non-contraindicated regimen."
            );
        }
        return success();
    }
    private DosagePlan parseTypedJson(String json) { /* Jackson deserialization */ return new DosagePlan("A10BA02", 0, 24); }
}

public interface ClinicalDosingAssistant {
    @SystemMessage("Extract structured regimen parameters strictly matching patient labs.")
    @OutputGuardrails(RenalContraindicationGuardrail.class)
    DosagePlan proposeRegimen(@UserMessage String clinicalNote);
}
```

---

## 3. Architecture Profile & Production Trade-Offs

| Dimension | Specification & Engineering Trade-Off |
| :--- | :--- |
| **Kautz Taxonomy Role** | **Type 3 (`Neuro \\| Symbolic`) Integration Layer** when `@Tool` & `@OutputGuardrails` delegate to `Timefold`, `Drools`, `SHACL`, or `SQL` AST verifiers |
| **Key Strength** | Cleanest Java interface ergonomics (`@AiService`), built-in `reprompt` guardrails, `Spring Boot` + `Quarkus` + plain-Java portability, and `GraalVM` native binaries |
| **Standalone Limitation** | Guardrail retry loops are local to a single `@AiService` call—multi-step classical action planning (`STRIPS`/`GOAP`) and `AGM` belief contraction require pairing with [`Embabel`](embabel-agent-goap.md), [`Drools`](apache-kie-drools-kogito-dmn.md), or [`YPipe`](ypipe-manifold-platform.md) |
| **Repositories & License** | [`langchain4j/langchain4j`](https://github.com/langchain4j/langchain4j) · [`quarkiverse/quarkus-langchain4j`](https://github.com/quarkiverse/quarkus-langchain4j) · `Apache-2.0` |
