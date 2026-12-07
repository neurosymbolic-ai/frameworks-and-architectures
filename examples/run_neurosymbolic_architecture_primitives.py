#!/usr/bin/env python3
"""
Neuro-Symbolic Solver Taxonomy Micro-Benchmarks (Zero External Dependencies)
============================================================================

Self-contained Python 3 standard-library reference implementations and latency
micro-benchmarks across four foundational symbolic and neuro-symbolic primitives:

  1. Symbolic Constraint & Precondition Solver (Linear & Domain Invariants)
  2. Kleene Strong 3-Valued Epistemic Logic (TRUE, FALSE, UNKNOWN & Abstention Gate)
  3. Semi-Naive Datalog Fixed-Point Transitive Closure (vs. Naive Bottom-Up Evaluation)
  4. Closed-Loop LLM-Modulo Verifier (Mock Neural Proposer + Counterexample Feedback)

Usage:
    python3 examples/run_neurosymbolic_architecture_primitives.py
"""

from __future__ import annotations

import time
from dataclasses import dataclass
from enum import IntEnum
from typing import Callable


# ---------------------------------------------------------------------------
# 1. Symbolic Precondition & Numeric Invariant Solver
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class ActionProposal:
    drug_atc: str
    single_dose_mg: float
    daily_cumulative_mg: float
    patient_egfr_ml_min: float
    concurrent_atc_classes: frozenset[str]


@dataclass(frozen=True)
class InvariantRule:
    rule_id: str
    description: str
    predicate: Callable[[ActionProposal], bool]


CLINICAL_INVARIANTS: tuple[InvariantRule, ...] = (
    InvariantRule(
        rule_id="INV-POSOLOGY-POSITIVE",
        description="Single and cumulative daily doses must be strictly positive and monotonic",
        predicate=lambda p: 0.0 < p.single_dose_mg <= p.daily_cumulative_mg,
    ),
    InvariantRule(
        rule_id="INV-METFORMIN-EGFR-30",
        description="WHO ATC A10BA02 (Metformin) is contraindicated when eGFR < 30 mL/min",
        predicate=lambda p: not (p.drug_atc == "A10BA02" and p.patient_egfr_ml_min < 30.0),
    ),
    InvariantRule(
        rule_id="INV-METFORMIN-MAX-DAILY",
        description="Maximum cumulative adult daily dose of A10BA02 must not exceed 2,000 mg",
        predicate=lambda p: not (p.drug_atc == "A10BA02" and p.daily_cumulative_mg > 2000.0),
    ),
    InvariantRule(
        rule_id="INV-DUAL-RAAS-BLOCKADE",
        description="Concurrent ACE inhibitor (C09A) and ARB (C09C) blockade is prohibited",
        predicate=lambda p: not (
            (p.drug_atc.startswith("C09A") and "C09C" in p.concurrent_atc_classes)
            or (p.drug_atc.startswith("C09C") and "C09A" in p.concurrent_atc_classes)
        ),
    ),
)


def evaluate_symbolic_constraints(
    proposal: ActionProposal,
    rules: tuple[InvariantRule, ...] = CLINICAL_INVARIANTS,
) -> tuple[bool, list[str]]:
    """Return (is_valid, unsat_core_rule_ids) over all registered invariants."""
    unsat_core = [rule.rule_id for rule in rules if not rule.predicate(proposal)]
    return len(unsat_core) == 0, unsat_core


# ---------------------------------------------------------------------------
# 2. Kleene Strong 3-Valued Epistemic Logic (K3) & Abstention Gate
# ---------------------------------------------------------------------------

class K3(IntEnum):
    """Kleene strong 3-valued truth lattice ordered FALSE (-1) < UNKNOWN (0) < TRUE (+1)."""

    FALSE = -1
    UNKNOWN = 0
    TRUE = 1

    def __invert__(self) -> K3:
        return K3(-int(self))

    def __and__(self, other: K3) -> K3:
        return K3(min(int(self), int(other)))

    def __or__(self, other: K3) -> K3:
        return K3(max(int(self), int(other)))

    def implies(self, consequent: K3) -> K3:
        return (~self) | consequent


def verify_kleene_axioms() -> int:
    """Exhaustively check K3 truth-table identities and De Morgan laws."""
    domain = (K3.FALSE, K3.UNKNOWN, K3.TRUE)
    checks = 0
    for a in domain:
        assert ~~a == a
        checks += 1
        for b in domain:
            # De Morgan's Laws hold in Strong Kleene K3
            assert ~(a & b) == (~a | ~b)
            assert ~(a | b) == (~a & ~b)
            # Material implication definition
            assert a.implies(b) == (~a | b)
            checks += 3
    # Crucial epistemic distinction: FALSE & UNKNOWN == FALSE, whereas TRUE & UNKNOWN == UNKNOWN
    assert (K3.FALSE & K3.UNKNOWN) == K3.FALSE
    assert (K3.TRUE & K3.UNKNOWN) == K3.UNKNOWN
    assert K3.UNKNOWN.implies(K3.UNKNOWN) == K3.UNKNOWN
    return checks + 3


def epistemic_execution_gate(
    budget_approved: K3,
    sanctions_clear: K3,
    schema_valid: K3,
) -> str:
    """Map 3-valued precondition conjunction to COMMIT, REJECT, or ABSTAIN_FETCH_STATE."""
    verdict = budget_approved & sanctions_clear & schema_valid
    if verdict == K3.TRUE:
        return "COMMIT"
    if verdict == K3.FALSE:
        return "REJECT"
    return "ABSTAIN_FETCH_STATE"


# ---------------------------------------------------------------------------
# 3. Semi-Naive Datalog Fixed-Point Transitive Closure
# ---------------------------------------------------------------------------

EdgeSet = set[tuple[str, str]]


def datalog_naive_closure(edges: EdgeSet) -> tuple[EdgeSet, int]:
    """Classical naive Datalog fixpoint: recomputes full join R o E every iteration."""
    reachable: EdgeSet = set(edges)
    adj: dict[str, set[str]] = {}
    for src, dst in edges:
        adj.setdefault(src, set()).add(dst)

    derived_ops = 0
    while True:
        new_facts: EdgeSet = set()
        for x, y in reachable:
            for z in adj.get(y, ()):
                derived_ops += 1
                if (x, z) not in reachable:
                    new_facts.add((x, z))
        if not new_facts:
            break
        reachable |= new_facts
    return reachable, derived_ops


def datalog_seminaive_closure(edges: EdgeSet) -> tuple[EdgeSet, int]:
    """
    Semi-naive Datalog fixpoint:
      Delta_0(X, Y) := edge(X, Y)
      Delta_{i+1}(X, Z) := (Delta_i(X, Y) join edge(Y, Z)) \\ Reachable_i
    Avoids re-deriving previously proved tuples across fixpoint strata.
    """
    reachable: EdgeSet = set(edges)
    delta: EdgeSet = set(edges)
    adj: dict[str, set[str]] = {}
    for src, dst in edges:
        adj.setdefault(src, set()).add(dst)

    derived_ops = 0
    while delta:
        next_delta: EdgeSet = set()
        for x, y in delta:
            for z in adj.get(y, ()):
                derived_ops += 1
                candidate = (x, z)
                if candidate not in reachable:
                    reachable.add(candidate)
                    next_delta.add(candidate)
        delta = next_delta
    return reachable, derived_ops


# ---------------------------------------------------------------------------
# 4. Closed-Loop LLM-Modulo Verification (Kambhampati Kautz Type 6 Pattern)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class AllocationPlan:
    warehouse_a: int
    warehouse_b: int
    warehouse_c: int
    expedited_cost_eur: int


class MockNeuralProposer:
    """
    Deterministic stand-in for an autoregressive LLM proposing integer allocations
    and refining its hypothesis solely from formal solver counterexample diagnostics.
    """

    def __init__(self) -> None:
        self.calls = 0

    def propose(self, counterexamples: list[str]) -> AllocationPlan:
        self.calls += 1
        if not counterexamples:
            # Attempt 1: Plausible hallucination (violates demand=120, cap_a<=50, and arithmetic)
            return AllocationPlan(warehouse_a=70, warehouse_b=30, warehouse_c=10, expedited_cost_eur=3500)
        if "ERR_CAPACITY_A_MAX_50" in counterexamples:
            # Attempt 2: Fixes warehouse_a<=50, sum=120, and exact math, but exceeds 4,000 EUR cap (4,250 EUR)
            return AllocationPlan(warehouse_a=50, warehouse_b=45, warehouse_c=25, expedited_cost_eur=4250)
        # Attempt 3: Satisfies demand=120, capacities, exact cost formula (3,800 EUR), and <=4,000 EUR cap
        return AllocationPlan(warehouse_a=50, warehouse_b=30, warehouse_c=40, expedited_cost_eur=3800)


def verify_allocation_modulo(plan: AllocationPlan) -> list[str]:
    """Formal linear-integer invariant verifier emitting minimal diagnostic codes."""
    violations: list[str] = []
    total_units = plan.warehouse_a + plan.warehouse_b + plan.warehouse_c
    if total_units != 120:
        violations.append(f"ERR_DEMAND_SUM_120 (got {total_units})")
    if not (0 <= plan.warehouse_a <= 50):
        violations.append("ERR_CAPACITY_A_MAX_50")
    if not (0 <= plan.warehouse_b <= 60):
        violations.append("ERR_CAPACITY_B_MAX_60")
    if not (0 <= plan.warehouse_c <= 40):
        violations.append("ERR_CAPACITY_C_MAX_40")
    expected_cost = 30 * plan.warehouse_a + 50 * plan.warehouse_b + 20 * plan.warehouse_c
    if plan.expedited_cost_eur != expected_cost:
        violations.append(f"ERR_ARITHMETIC_DRIFT (expected {expected_cost})")
    if plan.expedited_cost_eur > 4000:
        violations.append("ERR_BUDGET_CAP_4000")
    return violations


def run_llm_modulo_loop(max_rounds: int = 5) -> tuple[AllocationPlan, int]:
    proposer = MockNeuralProposer()
    feedback: list[str] = []
    for round_idx in range(1, max_rounds + 1):
        candidate = proposer.propose(feedback)
        feedback = verify_allocation_modulo(candidate)
        if not feedback:
            return candidate, round_idx
    raise RuntimeError(f"LLM-Modulo loop failed to converge within {max_rounds} rounds: {feedback}")


# ---------------------------------------------------------------------------
# Benchmark Driver & Self-Tests
# ---------------------------------------------------------------------------

def main() -> None:
    print("=" * 78)
    print("Neuro-Symbolic Frameworks & Architectures — 4-Primitive Reference Suite")
    print("=" * 78)

    # 1. Symbolic Precondition Benchmark
    safe_order = ActionProposal("A10BA02", 500.0, 1000.0, 68.0, frozenset({"C10AA"}))
    bad_order = ActionProposal("A10BA02", 850.0, 2550.0, 24.0, frozenset({"C09A"}))

    t0 = time.perf_counter()
    iterations = 10_000
    for _ in range(iterations):
        ok_safe, core_safe = evaluate_symbolic_constraints(safe_order)
        ok_bad, core_bad = evaluate_symbolic_constraints(bad_order)
    t1 = time.perf_counter()

    assert ok_safe and core_safe == []
    assert (not ok_bad) and set(core_bad) == {"INV-METFORMIN-EGFR-30", "INV-METFORMIN-MAX-DAILY"}
    us_per_eval = ((t1 - t0) * 1e6) / (iterations * 2)
    print(f"[1/4] Symbolic Invariant & UNSAT-Core Gate : {us_per_eval:6.2f} us/eval  (20,000 checks) [PASS]")

    # 2. Kleene 3-Valued Epistemic Logic Benchmark
    t0 = time.perf_counter()
    identities_checked = verify_kleene_axioms()
    for _ in range(iterations):
        g_commit = epistemic_execution_gate(K3.TRUE, K3.TRUE, K3.TRUE)
        g_abstain = epistemic_execution_gate(K3.TRUE, K3.UNKNOWN, K3.TRUE)
        g_reject = epistemic_execution_gate(K3.UNKNOWN, K3.FALSE, K3.TRUE)
    t1 = time.perf_counter()

    assert g_commit == "COMMIT"
    assert g_abstain == "ABSTAIN_FETCH_STATE"
    assert g_reject == "REJECT"  # Short-circuits to REJECT even when another input is UNKNOWN
    us_k3 = ((t1 - t0) * 1e6) / (iterations * 3)
    print(f"[2/4] Kleene K3 Epistemic Abstention Gate  : {us_k3:6.2f} us/gate  ({identities_checked} axioms verified) [PASS]")

    # 3. Semi-Naive vs. Naive Datalog Transitive Closure
    # Build a 45-node hierarchical ontology chain + branching DAG
    ontology_edges: EdgeSet = {(f"cls_{i}", f"cls_{i + 1}") for i in range(40)}
    ontology_edges |= {(f"sub_{i}", f"cls_{i * 4}") for i in range(5)}

    t0 = time.perf_counter()
    naive_closure, naive_ops = datalog_naive_closure(ontology_edges)
    t_naive_ms = (time.perf_counter() - t0) * 1e3

    t0 = time.perf_counter()
    seminaive_closure, seminaive_ops = datalog_seminaive_closure(ontology_edges)
    t_seminaive_ms = (time.perf_counter() - t0) * 1e3

    assert naive_closure == seminaive_closure
    assert len(seminaive_closure) == 985
    assert seminaive_ops < naive_ops
    op_reduction = naive_ops / seminaive_ops
    print(
        f"[3/4] Datalog Transitive Closure (985 facts): semi-naive {t_seminaive_ms:5.2f} ms ({seminaive_ops} joins) "
        f"vs naive {t_naive_ms:5.2f} ms ({naive_ops} joins, {op_reduction:.1f}x fewer joins) [PASS]"
    )

    # 4. Closed-Loop LLM-Modulo Verification
    t0 = time.perf_counter()
    verified_plan, rounds_used = run_llm_modulo_loop(max_rounds=5)
    t_modulo_us = (time.perf_counter() - t0) * 1e6

    assert rounds_used == 3
    assert verify_allocation_modulo(verified_plan) == []
    print(
        f"[4/4] Closed-Loop LLM-Modulo Verifier      : {t_modulo_us:6.2f} us total "
        f"(converged in {rounds_used} counterexample rounds -> cost={verified_plan.expedited_cost_eur} EUR) [PASS]"
    )

    print("-" * 78)
    print("All 4 neuro-symbolic taxonomy self-checks succeeded (exit code 0).")


if __name__ == "__main__":
    main()
