# Timefold Solver (`TimefoldAI/timefold-solver`): JVM Combinatorial Constraint Solving Paired With LLMs

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[Timefold Solver](https://github.com/TimefoldAI/timefold-solver)** (`Apache-2.0` Community Edition / commercial Enterprise Edition, created by Geoffrey De Smet and the original `OptaPlanner` core team) is a **pure symbolic JVM constraint satisfaction and combinatorial optimization engine** (`Java` / `Kotlin`, first-class `Spring Boot` & `Quarkus` starters) with **no native neural or LLM component out of the box**. When paired externally with an LLM/neural front-end in a `Type 3` (`Neuro | Symbolic`) architecture, `Timefold` solves NP-hard planning problems—vehicle routing (`VRPTW`), hospital nurse rostering, factory job-shop scheduling, and field-service dispatch—where standalone LLMs struggle to maintain hard feasibility across multi-constraint combinatorial schedules.

---

## 1. Architectural Mechanics: Incremental `ConstraintStreams` + Metaheuristics

1. **`@PlanningEntity` & `@PlanningVariable` Domain Graph:** Domain objects stay plain Java classes/records—zero manual translation into opaque matrix indices.
2. **Incremental FP-Style `ConstraintStreams` (`Rete`/`Bavet` Join Networks):** Inspired by functional streams and relational `Rete` join networks (`Bavet` engine), `Timefold` recomputes *only the delta score* (`HardSoftScore`, which natively supports `long` ranges in Timefold 2.0+) when a candidate move swaps two shifts or stops—achieving **tens of thousands to ~100,000 incremental move evaluations per second depending on constraint complexity** (multi-threaded solving is a Timefold Solver Enterprise Edition feature).
3. **External Neuro-Symbolic Division of Labor (`Kautz Type 3`):**
   - **External Neural Front-End (`Spring AI` / `LangChain4j` / `GLiNER`):** Parses messy human emails (*"Dr. Weber cannot work night shifts next Tuesday and ICU needs 2 senior nurses"*) into typed `AvailabilityConstraint` records or dynamic `@ConstraintWeight` overrides.
   - **Symbolic Core (`Timefold`):** Searches millions of states via Late Acceptance / Tabu Search and mathematically certifies **`0hard` violations** before returning the schedule for natural-language summarization.

---

## 2. Idiomatic Java 21 Blueprint (`Timefold` `ConstraintProvider` Hard/Soft Invariants)

```java
import ai.timefold.solver.core.api.score.buildin.hardsoft.HardSoftScore;
import ai.timefold.solver.core.api.score.stream.Constraint;
import ai.timefold.solver.core.api.score.stream.ConstraintFactory;
import ai.timefold.solver.core.api.score.stream.ConstraintProvider;
import ai.timefold.solver.core.api.score.stream.Joiners;

// Note: @PlanningEntity Shift domain class omitted for brevity
public class HospitalShiftConstraintProvider implements ConstraintProvider {
    @Override
    public Constraint[] defineConstraints(ConstraintFactory factory) {
        return new Constraint[] {
            noOverlappingShifts(factory),
            requireIcuCertification(factory)
        };
    }

    private Constraint noOverlappingShifts(ConstraintFactory factory) {
        return factory.forEachUniquePair(Shift.class,
                Joiners.equal(Shift::getEmployeeId),
                Joiners.overlapping(Shift::getStart, Shift::getEnd))
            .penalize(HardSoftScore.ONE_HARD)
            .asConstraint("No overlapping shifts per clinician");
    }

    private Constraint requireIcuCertification(ConstraintFactory factory) {
        return factory.forEach(Shift.class)
            .filter(shift -> shift.isIcuWard() && !shift.getEmployee().hasIcuCert())
            .penalize(HardSoftScore.ONE_HARD)
            .asConstraint("ICU shift requires certified ICU clinician");
    }
}
```

---

## 3. Architecture Profile & Production Trade-Offs

| Dimension | Specification & Engineering Trade-Off |
| :--- | :--- |
| **Kautz Taxonomy Role** | **Pure Symbolic Engine $\rightarrow$ Type 3 (`Neuro \| Symbolic`) Optimization Half** when paired externally with a neural NLP translator; `Timefold` guarantees `0` hard-constraint violations |
| **Throughput & Footprint** | Pure JVM (`0` native C++ dependencies); tens of thousands to ~`100,000` incremental move evaluations/sec depending on constraint complexity (multi-threaded solving requires Enterprise Edition) |
| **Key Strength** | Scales to `1,000+` vehicles / `10,000+` shifts where both LLMs and exact MILP/SMT solvers time out, while exposing per-constraint diagnostics via `SolutionManager.analyze(...)` / `ScoreAnalysis` (advanced analysis and enterprise scale features tied to Enterprise Edition) |
| **Trade-Offs** | No native neural component; metaheuristic search guarantees feasibility (`0hard`) and near-optimality within a time budget, rather than formal `UNSAT` impossibility proofs (pair with `Z3`/`Clingo` when proving mathematical unsatisfiability) |
| **Repository & License** | [`TimefoldAI/timefold-solver`](https://github.com/TimefoldAI/timefold-solver) · `Apache-2.0` Community Edition / commercial Enterprise Edition (`Java 17+` for `1.x`, `Java 21+` for `2.x` · `Kotlin · Spring Boot & Quarkus`) |
