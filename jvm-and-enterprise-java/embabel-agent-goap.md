# Embabel (`embabel/embabel-agent`): Rod Johnson's Symbolic `GOAP` Planning Agent Framework for the JVM

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[Embabel](https://github.com/embabel/embabel-agent)** (`Apache-2.0`, created by **Rod Johnson**, founder of the Spring Framework, built in Kotlin & Java on top of [`Spring AI`](spring-ai.md)) is one of the clearest modern examples of a **native coupled Neuro-Symbolic Agent Architecture (`Kautz Type 4` `Symbolic[Neuro]` / modular `Type 2–3`) on the JVM**. Rather than letting an LLM improvise multi-step tool chains (`ReAct`) or forcing engineers to hard-wire brittle static `LangGraph` edges, Embabel uses a **deterministic symbolic `GOAP` (*Goal-Oriented Action Planning* — STRIPS/A* search) planner** over strongly typed JVM domain models.

---

## 1. Architectural Mechanics: Why `GOAP` Beats `ReAct` and Static Graphs

1. **Typed Domain Blackboard & Symbolic Preconditions/Effects:** Every `@Action` method on an `@Agent` bean declares **compile-time typed JVM input parameters (preconditions)** and **typed JVM return objects (postcondition effects)**, plus optional symbolic `@Condition` predicates (`TRUE` / `FALSE` over world state).
2. **Deterministic Non-LLM `GOAP` Pathfinding (`A*` Backward/Forward Search):** Given a `@AchievesGoal` target type, Embabel's **symbolic planner**—not an LLM!—searches the hypergraph of available `@Action` signatures and `@Condition` predicates in microseconds to compute the lowest-cost provably valid execution plan.
3. **Continuous `OODA` Replanning Loop (*Observe–Orient–Decide–Act*):** After *every* action executes and adds/updates typed facts on the blackboard, the symbolic `GOAP` solver re-evaluates all preconditions and dynamically replans if new facts invalidate the previous path—preventing multi-hop reliability decay (such as an illustrative $0.80^k$ step-compounding failure cascade).

---

## 2. Idiomatic Java Blueprint (`Embabel` Typed `@Agent`, `@Action` & Symbolic `GOAP`)

```java
import com.embabel.agent.api.annotation.AchievesGoal;
import com.embabel.agent.api.annotation.Action;
import com.embabel.agent.api.annotation.Agent;
import com.embabel.agent.api.annotation.Condition;
import com.embabel.agent.api.common.OperationContext;

@Agent(description = "Deterministic GOAP accounts-payable verification agent")
public class AccountsPayableGoapAgent {

    public record InvoiceDocument(String rawText) {}
    public record ExtractedInvoice(String vendorLei, double amountEur) {}
    public record SanctionsClearance(String vendorLei, boolean cleared) {}
    public record ApprovedPaymentOrder(String vendorLei, double amountEur, String auditProof) {}

    @Action // Precondition: InvoiceDocument exists -> Effect: produces ExtractedInvoice
    public ExtractedInvoice extractInvoice(InvoiceDocument doc, OperationContext ctx) {
        return ctx.promptRunner().createObject("Extract LEI and EUR total: " + doc.rawText(), ExtractedInvoice.class);
    }

    @Action // Deterministic symbolic registry lookup (zero LLM involvement)
    public SanctionsClearance checkGleifAndSanctions(ExtractedInvoice inv) {
        boolean ok = inv.vendorLei().length() == 20 && inv.amountEur() <= 50_000.0;
        return new SanctionsClearance(inv.vendorLei(), ok);
    }

    @Condition(name = "isSanctionsCleared")
    public boolean isSanctionsCleared(SanctionsClearance sc) {
        return sc.cleared();
    }

    @AchievesGoal(description = "Issue a formally cleared payment order")
    @Action(pre = {"isSanctionsCleared"}) // GOAP solver ONLY schedules this if isSanctionsCleared == true!
    public ApprovedPaymentOrder commitPayment(ExtractedInvoice inv, SanctionsClearance sc) {
        return new ApprovedPaymentOrder(inv.vendorLei(), inv.amountEur(), "GOAP_VERIFIED_LEI:" + sc.vendorLei());
    }
}
```

---

## 3. Architecture Profile & Production Trade-Offs

| Dimension | Specification & Engineering Trade-Off |
| :--- | :--- |
| **Kautz Taxonomy Role** | **Type 4 (`Symbolic[Neuro]`) / Modular Type 2–3 (`Neuro \| Symbolic`)** — classical symbolic `GOAP` (`STRIPS`/`A*`) planner orchestrating bounded neural steps |
| **Planning Overhead** | Typical CPU symbolic `GOAP` planning latency is sub-millisecond to low-millisecond for small/medium enterprise action graphs (`10–200` typed actions) |
| **Key Strength** | Eliminates both `ReAct` planning drift and manual `LangGraph` edge spaghetti; leverages full `Spring Boot` DI, unit testing of individual `@Action` methods, and compile-time Kotlin/Java type safety |
| **Trade-Offs** | Focused on JVM code-first SDK development (requires Java/Kotlin developers to author domain `record`/`data class` types rather than no-code visual canvases) |
| **Repository & License** | [`embabel/embabel-agent`](https://github.com/embabel/embabel-agent) · `Apache-2.0` (`Kotlin / Java 21 · Spring AI`) |
