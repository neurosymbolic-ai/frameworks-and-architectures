# LangChain4j & Quarkus LangChain4j: Declarative JVM `@AiService` / `@RegisterAiService` Interfaces, `OutputGuardrail` Critics & GraalVM Native Agents

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[LangChain4j](https://github.com/langchain4j/langchain4j)** (`Apache-2.0`, created by Dmytro Liubarskyi & community) and **[Quarkus LangChain4j](https://github.com/quarkiverse/quarkus-langchain4j)** (`Apache-2.0`, led by the Red Hat Quarkus team & community) form a general **JVM LLM orchestration SDK** with **no built-in symbolic solver, theorem prover, rule engine, or formal planner out of the box**. Its value for neuro-symbolic engineering comes from **compile-time type safety**, **declarative AI service interfaces** (`@AiService` in Spring Boot / `AiServices.create(...)` in core Java; `@RegisterAiService` in Quarkus), and **`InputGuardrail` / `OutputGuardrail` retry hooks** that become a Kautz Type 3 (`Neuro | Symbolic` / `LLM-Modulo`) integration layer when developers wire external symbolic verifiers or deterministic domain rules into `validate(...)` or `@Tool`.

---

## 1. Architectural Mechanics & Neuro-Symbolic Integration

1. **Declarative AI Service Proxies Over Java `interface` Contracts:** Rather than untyped Python dictionaries (`dict[str, Any]`), developers declare plain Java interfaces returning Java `record` types, `enum` classifications, or `boolean` predicates. Core `LangChain4j` (`AiServices.create(...)` / Spring Boot `@AiService`) uses **runtime JDK dynamic proxies (reflection)**, whereas **Quarkus LangChain4j (`@RegisterAiService`)** generates proxy implementations at **build time** (`GraalVM` native-image ready).
2. **`OutputGuardrail` Closed-Loop `reprompt(...)` (`LLM-Modulo` Hook):** `LangChain4j` provides an `OutputGuardrail` validation contract returning `OutputGuardrailResult.success()`, `fatal(...)`, or **`reprompt(message, repromptPrompt)`**. It does not perform symbolic reasoning on its own, but plugging a deterministic [`Timefold`](timefold-solver.md) constraint check, [`Drools`](apache-kie-drools-kogito-dmn.md) rule session, [`Z3`](https://github.com/Z3Prover/z3) SMT check, or domain invariant into `OutputGuardrail.validate(...)` turns a service call into a closed-loop **Generate-Test-Critique** unit.
3. **Quarkus Ecosystem Synergy (`Red Hat` Stack):** Integrates directly in-process with `Timefold Solver`, `Apache KIE Drools / Kogito`, and `Hibernate ORM Panache` inside sub-second GraalVM native containers (typically tens to hundreds of milliseconds startup depending on extensions and configuration).

---

## 2. Idiomatic Java 21 Blueprint (`Quarkus LangChain4j` `@RegisterAiService` + `OutputGuardrail`)

```java
import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.ObjectMapper;
import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.guardrail.OutputGuardrail;
import dev.langchain4j.guardrail.OutputGuardrailResult;
import dev.langchain4j.service.SystemMessage;
import dev.langchain4j.service.UserMessage;
import dev.langchain4j.service.guardrail.OutputGuardrails;
import io.quarkiverse.langchain4j.RegisterAiService;

@RegisterAiService // Quarkus build-time proxy (use dev.langchain4j.service.spring.AiService in Spring Boot)
public interface ClinicalDosingAssistant {

    record DosagePlan(String atcDrugCode, double dailyDoseMg, int patientEgfr) {}

    class RenalContraindicationGuardrail implements OutputGuardrail {
        private static final ObjectMapper MAPPER = new ObjectMapper();

        @Override
        public OutputGuardrailResult validate(AiMessage responseFromLLM) {
            final DosagePlan plan;
            try {
                plan = MAPPER.readValue(responseFromLLM.text(), DosagePlan.class);
            } catch (JsonProcessingException e) {
                return reprompt("Invalid JSON DosagePlan.", "Return valid JSON matching DosagePlan.");
            }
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
    }

    @SystemMessage("Extract structured regimen parameters strictly matching patient labs.")
    @OutputGuardrails(RenalContraindicationGuardrail.class)
    DosagePlan proposeRegimen(@UserMessage String clinicalNote);
}
```

---

## 3. Architecture Profile & Production Trade-Offs

| Dimension | Specification & Engineering Trade-Off |
| :--- | :--- |
| **Kautz Taxonomy Role** | **General LLM Orchestration SDK $\rightarrow$ Type 3 (`Neuro \| Symbolic` / `LLM-Modulo`) Integration Layer** when `@Tool` or `@OutputGuardrails` invoke external `Timefold`, `Drools`, `SHACL`, or `SQL` AST verifiers |
| **Key Strength** | Clean Java interface ergonomics (`@AiService` in Spring Boot / `@RegisterAiService` in Quarkus), built-in `reprompt` validation hooks, plain-Java portability, and `GraalVM` native binaries via Quarkus |
| **Standalone Limitation** | No built-in symbolic solver, planner, or rule engine; guardrail retry loops are local to a single service call—multi-step classical action planning (`STRIPS`/`GOAP`) and `AGM` belief contraction require pairing with [`Embabel`](embabel-agent-goap.md), [`Drools`](apache-kie-drools-kogito-dmn.md), or [`YPipe`](ypipe-manifold-platform.md) |
| **Repositories & License** | [`langchain4j/langchain4j`](https://github.com/langchain4j/langchain4j) · [`quarkiverse/quarkus-langchain4j`](https://github.com/quarkiverse/quarkus-langchain4j) · `Apache-2.0` |
