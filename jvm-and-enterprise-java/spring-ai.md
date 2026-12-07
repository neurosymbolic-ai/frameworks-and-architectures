# Spring AI (`spring-projects/spring-ai`): Enterprise JVM Orchestration, `CallAdvisor` Interceptors & Neuro-Symbolic Tool Gates

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[Spring AI](https://github.com/spring-projects/spring-ai)** (`Apache-2.0`, VMware / Broadcom Spring Team) brings Spring Boot's portable dependency-injection abstractions (`ChatClient`, `CallAdvisor`, `ToolCallback`, `BeanOutputConverter`, `VectorStore`, and the official **Model Context Protocol (`MCP`) Java SDK**) to enterprise AI engineering. While `Spring AI` out of the box is a model-agnostic integration framework, its **recursive `Advisor` interceptor chain** and **in-process JVM memory model** make it one of the strongest foundations for **Kautz `Type 3 / Type 6` (`LLM-Modulo`) neuro-symbolic systems** in production banking, healthcare, and industrial Java landscapes.

---

## 1. Architectural Mechanics & Neuro-Symbolic Extension Points

1. **`CallAdvisor` & `ToolCallingAdvisor` as an `LLM-Modulo` Critic Ring:** Unlike rigid Python prompt chains, `Spring AI` routes every `ChatClientRequest` and `ToolExecutionResult` through an ordered stack of deterministic `CallAdvisor` interceptors. By placing a symbolic verifier (`Drools`, `Z3` JNI, `Apache Jena` `SHACL`, or Spring `SpEL`) inside a custom `CallAdvisor` or around `ToolCallingManager`, invalid tool calls are **mathematically blocked before side effects occur**, and minimal counterexample diagnostics are fed back into `ChatMemory` for closed-loop reformulation.
2. **Typed `ToolCallback` & `BeanOutputConverter` (`JSON Schema` Draft 2020-12):** Automatically synthesizes strict JSON Schemas from Java 21 `record` types and `@Tool` / `@ToolParam` annotations, enforcing compile-time type safety at the neural-symbolic boundary.
3. **Zero-IPC In-Process JVM Integration:** Because `ONNX Runtime` (`OrtSession`), `Apache KIE Drools`, `Timefold Solver`, `Apache Jena`, and `JDBC` connection pools all run natively inside the same JVM process, a `Spring AI` service can run a `22 ms` `INT8` [`GLiNER` symbolizer](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor) + `Drools` rule check + `PostgreSQL` read-only transaction with **zero Python HTTP sidecar serialization overhead**.

---

## 2. Idiomatic Java 21 Neuro-Symbolic Blueprint (`Spring AI` + Symbolic Precondition Gate)

```java
package com.example.neurosymbolic;

import org.springframework.ai.chat.client.ChatClient;
import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;
import java.math.BigDecimal;
import java.util.List;

public record CreditProposal(String accountId, String tier, BigDecimal amountUsd, boolean slaBreachVerified) {}

@Service
public class SymbolicSlaCritic {
    private static final BigDecimal MAX_CREDIT = new BigDecimal("5000.00");

    public List<String> verifyInvariants(CreditProposal p) {
        List<String> violations = new java.util.ArrayList<>();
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

@Service
public class VerifiedBillingTools {
    private final SymbolicSlaCritic critic;
    public VerifiedBillingTools(SymbolicSlaCritic critic) { this.critic = critic; }

    @Tool(description = "Issues an SLA credit ONLY after symbolic invariants pass.")
    public String issueVerifiedCredit(CreditProposal proposal) {
        List<String> unsatCore = critic.verifyInvariants(proposal);
        if (!unsatCore.isEmpty()) {
            // Returned directly to ToolCallingAdvisor for deterministic LLM-Modulo reformulation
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
| **Kautz Taxonomy Role** | **Level 1 Syntactic Host $\\rightarrow$ Upgrades cleanly to `Type 3 / Type 6` (`LLM-Modulo`)** when paired with JVM symbolic engines ([`Embabel`](embabel-agent-goap.md), [`Drools`](apache-kie-drools-kogito-dmn.md), [`Timefold`](timefold-solver.md), [`YPipe`](ypipe-manifold-platform.md)) |
| **Key Strength** | First-class Spring Boot DI, Spring Security OAuth2/RBAC, Micrometer OpenTelemetry tracing, and official Java `MCP` client/server SDK |
| **Standalone Limitation** | Does **not** ship a built-in formal planner, ontology reasoner, or `AGM` truth-maintenance engine—developers must wire those critics explicitly (or adopt [`Embabel`](embabel-agent-goap.md) / [`YPipe`](ypipe-manifold-platform.md) built on top of Spring AI) |
| **Repository & License** | [`spring-projects/spring-ai`](https://github.com/spring-projects/spring-ai) · `Apache-2.0` (`Java 17+ / 21+`) |
