# Spring AI (`spring-projects/spring-ai`): Enterprise JVM Orchestration, `CallAdvisor` Interceptors & Neuro-Symbolic Tool Gates

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[Spring AI](https://github.com/spring-projects/spring-ai)** (`Apache-2.0`, VMware / Broadcom Spring Team) is a **general JVM LLM orchestration and integration SDK**—bringing Spring Boot's portable abstractions (`ChatClient`, `CallAdvisor`, `ToolCallback`, `BeanOutputConverter`, `VectorStore`, and the official **Model Context Protocol (`MCP`) Java SDK**) to enterprise AI engineering. While `Spring AI` ships **no built-in symbolic solver, formal planner, ontology reasoner, or truth-maintenance engine out of the box**, its **recursive `Advisor` interceptor chain** and **in-process JVM memory model** make it a strong integration host for **Kautz `Type 3` (`Neuro | Symbolic` / `LLM-Modulo`) systems** when coupled externally with symbolic critics in production banking, healthcare, and industrial Java landscapes.

---

## 1. Architectural Mechanics & Neuro-Symbolic Extension Points

1. **`CallAdvisor` (`1.0+`) & `ToolCallingAdvisor` (`2.0+`) as an `LLM-Modulo` Critic Ring:** `Spring AI` (`1.0+`) routes `ChatClient` requests through an ordered stack of deterministic `CallAdvisor` interceptors, and `Spring AI 2.0+` adds `ToolCallingAdvisor` for advisor-driven tool-calling loops. By placing an external symbolic verifier (`Drools`, `Z3` JNI, `Apache Jena` `SHACL`, or Spring `SpEL`) inside a custom `CallAdvisor` or around tool execution, invalid tool calls can be blocked before side effects occur and counterexample diagnostics fed back into `ChatMemory` for closed-loop reformulation.
2. **Typed `ToolCallback` & `BeanOutputConverter` (`JSON Schema` Draft 2020-12):** Automatically synthesizes strict JSON Schemas from Java 21 `record` types and `@Tool` / `@ToolParam` annotations, enforcing compile-time type safety at the neural-symbolic boundary.
3. **Zero-IPC In-Process JVM Integration:** Because `ONNX Runtime` (`OrtSession`), `Apache KIE Drools`, `Timefold Solver`, `Apache Jena`, and `JDBC` connection pools can all run inside the same JVM process, a `Spring AI` service can integrate custom `ONNX Runtime` `OrtSession` wrapping (for example, [`ypipe/gliner-neuro-symbolic-extractor`](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor), whose model card self-reports `~22 ms` `INT8` latency on laptop CPUs—Spring AI does not ship native `GLiNER-RelEx` support out of the box) alongside `Drools` rule checks and `PostgreSQL` read-only transactions without Python HTTP sidecar serialization overhead.

---

## 2. Idiomatic Java 21 Blueprint (`Spring AI` `@Tool` Symbolic Precondition Gate)

```java
package com.example.neurosymbolic;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;
import java.math.BigDecimal;
import java.util.ArrayList;
import java.util.List;

// Deterministic precondition gate inside a Spring AI @Tool (optionally complemented globally via CallAdvisor / Spring AI 2.0+ ToolCallingAdvisor)
@Service
public class VerifiedBillingTools {

    public record CreditProposal(String accountId, String tier, BigDecimal amountUsd, boolean slaBreachVerified) {}

    public static class SymbolicSlaCritic {
        private static final BigDecimal MAX_CREDIT = new BigDecimal("5000.00");

        public List<String> verifyInvariants(CreditProposal p) {
            List<String> violations = new ArrayList<>();
            if (!"ENTERPRISE".equals(p.tier())) {
                violations.add("ONTOLOGY_INVARIANT: Account tier '" + p.tier() + "' != ENTERPRISE.");
            }
            if (!p.slaBreachVerified()) {
                violations.add("PRECONDITION_INVARIANT: verifySlaBreach() must equal TRUE before credit issuance.");
            }
            if (p.amountUsd().compareTo(MAX_CREDIT) > 0) {
                violations.add("ARITHMETIC_INVARIANT: Proposed $" + p.amountUsd() + " exceeds $5000.00 cap.");
            }
            return violations;
        }
    }

    private final SymbolicSlaCritic critic = new SymbolicSlaCritic();

    @Tool(description = "Issues an SLA credit ONLY after symbolic invariants pass.")
    public String issueVerifiedCredit(CreditProposal proposal) {
        List<String> unsatCore = critic.verifyInvariants(proposal);
        if (!unsatCore.isEmpty()) {
            // Returned to the Spring AI tool loop for deterministic LLM-Modulo reformulation
            return "HARD_BLOCKED_UNSAT: " + String.join(" | ", unsatCore);
        }
        return "CERTIFIED_EXECUTED: Credited $" + proposal.amountUsd() + " to " + proposal.accountId();
    }
}
```

---

## 3. Architecture Profile & Production Trade-Offs

| Dimension | Specification & Engineering Trade-Off |
| :--- | :--- |
| **Kautz Taxonomy Role** | **General LLM Orchestration SDK $\rightarrow$ Upgrades to `Type 3` (`Neuro \| Symbolic` / `LLM-Modulo`)** when paired externally with JVM symbolic engines ([`Embabel`](embabel-agent-goap.md), [`Drools`](apache-kie-drools-kogito-dmn.md), [`Timefold`](timefold-solver.md), [`YPipe`](ypipe-manifold-platform.md)) |
| **Key Strength** | First-class Spring Boot DI, Spring Security OAuth2/RBAC, Micrometer OpenTelemetry tracing, `CallAdvisor` (`1.0+`) / `ToolCallingAdvisor` (`2.0+`), and official Java `MCP` client/server SDK |
| **Standalone Limitation** | Does **not** ship a built-in formal planner, ontology reasoner, `GLiNER` extractor, or `AGM` truth-maintenance engine—developers must wire those critics explicitly (or adopt [`Embabel`](embabel-agent-goap.md) / [`YPipe`](ypipe-manifold-platform.md) built on top of Spring AI) |
| **Repository & License** | [`spring-projects/spring-ai`](https://github.com/spring-projects/spring-ai) · `Apache-2.0` (`Spring AI 1.0+ / 2.0+` · `Java 17+ / 21+`) |
