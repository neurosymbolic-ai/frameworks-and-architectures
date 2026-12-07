"""Self-contained LLM-Modulo Loop (Kambhampati et al., ICML 2024, arXiv:2402.01817).

Demonstrates an untrusted neural candidate planner wrapped inside a closed loop
with deterministic Schema, Ontology, Precondition, and Arithmetic CPU critics.
Zero external dependencies (Python 3.10+ stdlib only).
"""

from typing import Dict, List, Tuple

ACCOUNT_ONTOLOGY: Dict[str, str] = {
    "Account_402": "STANDARD",
    "Account_901": "ENTERPRISE",
}
MAX_SINGLE_CREDIT_USD: float = 5000.0


def mock_local_slm_planner(user_goal: str, feedback: str, attempt: int) -> Dict[str, object]:
    """Deterministic simulation of a compact local SLM refining its conjecture from critic feedback."""
    if attempt == 0:
        # Initial flawed conjecture: skips SLA verification, wrong tier, exceeds cap
        return {
            "goal": user_goal,
            "account_id": "Account_402",
            "steps": ["get_outages", "issue_credit"],
            "amount": 7500.0,
        }
    if "ONTOLOGY_CRITIC" in feedback and attempt == 1:
        # Second conjecture: fixes account & cap, but still omits verify_sla precondition
        return {
            "goal": user_goal,
            "account_id": "Account_901",
            "steps": ["get_outages", "issue_credit"],
            "amount": 4500.0,
        }
    # Final repaired conjecture satisfying all 4 symbolic critics
    return {
        "goal": user_goal,
        "account_id": "Account_901",
        "steps": ["get_outages", "verify_sla", "issue_credit"],
        "amount": 4500.0,
    }


def evaluate_symbolic_critics(plan: Dict[str, object], state: Dict[str, object]) -> List[str]:
    """Bank of 4 deterministic CPU critics evaluating a candidate plan in <1 ms."""
    errors: List[str] = []
    steps = plan.get("steps")
    if not isinstance(steps, list) or not steps:
        errors.append("SCHEMA_CRITIC: 'steps' must be a non-empty ordered list.")
        return errors

    account_id = str(plan.get("account_id", ""))
    tier = ACCOUNT_ONTOLOGY.get(account_id, "UNKNOWN")
    if tier != "ENTERPRISE":
        errors.append(f"ONTOLOGY_CRITIC: Account '{account_id}' has tier '{tier}' != 'ENTERPRISE'.")

    sla_verified = bool(state.get("sla_verified", False)) or (
        "verify_sla" in steps and steps.index("verify_sla") < steps.index("issue_credit")
        if "issue_credit" in steps
        else True
    )
    if "issue_credit" in steps and not sla_verified:
        errors.append("PRECONDITION_CRITIC: Must call 'verify_sla' before 'issue_credit'.")

    amount = float(plan.get("amount", 0.0))
    if amount > MAX_SINGLE_CREDIT_USD:
        errors.append(f"MATH_CRITIC: Amount ${amount:.2f} exceeds ${MAX_SINGLE_CREDIT_USD:.2f} cap.")

    return errors


def execute_certified_plan(plan: Dict[str, object]) -> Dict[str, object]:
    """Executes the plan only after every formal critic votes PASS."""
    return {
        "status": "CERTIFIED_AND_EXECUTED",
        "account_id": plan["account_id"],
        "executed_steps": list(plan["steps"]),  # type: ignore[arg-type]
        "credited_usd": plan["amount"],
    }


def run_llm_modulo_loop(
    user_goal: str, state: Dict[str, object], max_iters: int = 4
) -> Tuple[Dict[str, object], List[List[str]]]:
    """Closed Generate-Test-Critique loop (LLM-Modulo)."""
    feedback = ""
    critic_trace: List[List[str]] = []
    for attempt in range(max_iters):
        plan = mock_local_slm_planner(user_goal, feedback, attempt)
        errors = evaluate_symbolic_critics(plan, state)
        critic_trace.append(errors)
        if not errors:
            return execute_certified_plan(plan), critic_trace
        feedback = "REFORMULATE PLAN — FIX FORMAL VIOLATIONS:\n" + "\n".join(errors)

    raise RuntimeError("Plan failed formal verification within iteration budget.")


if __name__ == "__main__":
    goal = "Audit Q3 outages, verify SLA breach > 4h, and credit eligible Enterprise account."
    result, trace = run_llm_modulo_loop(goal, state={"sla_verified": False})

    assert len(trace) == 3, f"Expected 3 generate-critique passes, got {len(trace)}"
    assert any("ONTOLOGY_CRITIC" in e for e in trace[0])
    assert any("MATH_CRITIC" in e for e in trace[0])
    assert any("PRECONDITION_CRITIC" in e for e in trace[1])
    assert trace[2] == [], "Final pass must have zero critic violations"
    assert result["status"] == "CERTIFIED_AND_EXECUTED"
    assert result["executed_steps"] == ["get_outages", "verify_sla", "issue_credit"]
    assert float(result["credited_usd"]) <= MAX_SINGLE_CREDIT_USD

    for idx, errs in enumerate(trace, 1):
        print(f"[Pass {idx}] Critic Violations ({len(errs)}): {errs if errs else 'NONE -> ALL PASS'}")
    print("[Verified Result]:", result)
