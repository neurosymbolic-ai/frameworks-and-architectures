# Timefold Solver (`TimefoldAI/timefold-solver`): JVM Combinatorial Constraint Solving Paired With LLMs

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[Timefold Solver](https://github.com/TimefoldAI/timefold-solver)** (`Apache-2.0`, created by Geoffrey De Smet and the original `OptaPlanner` core team) is the leading open-source **JVM constraint satisfaction and combinatorial optimization engine** (`Java` / `Kotlin`, first-class `Spring Boot` & `Quarkus` starters). In enterprise neuro-symbolic architectures, `Timefold` solves the exact NP-hard planning problems—vehicle routing (`VRPTW`), hospital nurse rostering, factory job-shop scheduling, and field-service dispatch—where pure LLMs suffer `95%+` constraint violation rates once schedules exceed `15` variables.

---

## 1. Architectural Mechanics: Incremental `ConstraintStreams` + Metaheuristics

1. **`@PlanningEntity` & `@PlanningVariable` Domain Graph:** Domain objects stay plain Java classes/records—zero manual translation into opaque matrix indices.
2. **Incremental FP-Style `ConstraintStreams` (`Rete`/`Bavet` Join Networks):** Inspired by functional streams and relational `Rete` join networks (`Bavet` engine), `Timefold` recomputes *only the delta score* (`HardSoftLongScore`) when a candidate move swaps two shifts or stops—evaluating **`100,000+` candidate schedules per second on a single CPU core**.
3. **Neuro-Symbolic Division of Labor (`Kautz Type 3`):**
   - **Neural Front-End (`Spring AI` / `LangChain4j` / `GLiNER`):** Parses messy human emails (*"Dr. Weber cannot work night shifts next Tuesday and ICU needs 2 senior nurses"*) into typed `AvailabilityConstraint` records or dynamic `@ConstraintWeight` overrides.
   - **Symbolic Core (`Timefold`):** Searches millions of states via Late Acceptance / Tabu Search and mathematically certifies **`0hard` violations** before returning the schedule for natural-language summarization.

---

## 2. Idiomatic Java 21 Blueprint (`Timefold` `ConstraintProvider` Hard/Soft Invariants)

```java
import ai.timefold.solver.core.api.score.buildin.hardsoft.HardSoftScore;
import ai.timefold.solver.core.api.score.stream.Constraint;
import ai.timefold.solver.core.api.score.stream.ConstraintFactory;
import ai.timefold.solver.core.api.score.stream.ConstraintProvider;
import ai.timefold.solver.core.api.score.stream.Joiners;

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
| **Kautz Taxonomy Role** | **Type 3 (`Neuro \\| Symbolic`) Optimization Engine** — neural NLP translates preferences/constraints; `Timefold` guarantees `0` hard-constraint violations |
| **Throughput & Footprint** | Pure JVM (`0` native C++ dependencies), `100k+` incremental score evaluations/sec per CPU core |
| **Key Strength** | Scales effortlessly to `1,000+` vehicles / `10,000+` shifts where both LLMs and exact MILP/SMT solvers time out, while emitting per-constraint score explanations (`ScoreExplanation`) |
| **Trade-Offs** | Metaheuristic search guarantees feasibility (`0hard`) and near-optimality within a time budget, rather than formal `UNSAT` impossibility proofs (pair with `Z3`/`Clingo` when proving mathematical unsatisfiability) |
| **Repository & License** | [`TimefoldAI/timefold-solver`](https://github.com/TimefoldAI/timefold-solver) · `Apache-2.0` (`Java 17+ / Kotlin · Spring Boot & Quarkus`) |
