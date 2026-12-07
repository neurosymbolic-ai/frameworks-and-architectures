"""Self-contained 3-Ring Formal Verification Gate for AI Agents.

Enforces Ring 1 (Ontology Entity Unification), Ring 2 (Cumulative State & Arithmetic
Precondition Proof), and Ring 3 (Post-Condition Entailment Audit) outside the LLM.
Zero external dependencies (Python 3.10+ stdlib only).
"""

from typing import Dict, List

PARENT_ENTITY_ONTOLOGY: Dict[str, str] = {
    "vendor_a": "VENDOR_A_GROUP",
    "vendor_a_sub": "VENDOR_A_GROUP",
    "vendor_b": "VENDOR_B_GROUP",
}
MAX_DAILY_CAP: float = 10000.0


def execute_bank_wire(canonical_group: str, amount: float, ledger: Dict[str, float]) -> Dict[str, object]:
    """Simulated socket execution reachable ONLY after Ring 1 & Ring 2 proofs pass."""
    return {
        "status": "VERIFIED_EXECUTED",
        "canonical_group": canonical_group,
        "wired_amount": amount,
        "post_exposure": ledger[canonical_group],
    }


def formally_verified_transfer(candidate_call: Dict[str, object], ledger: Dict[str, float]) -> Dict[str, object]:
    """3-Ring zero-trust formal invariant gate around an untrusted neural tool call."""
    # Ring 1: Type & Ontology Entity Resolution (part_of subsidiary -> parent group)
    raw_payee = str(candidate_call.get("payee", "")).strip().lower()
    canonical_group = PARENT_ENTITY_ONTOLOGY.get(raw_payee)
    if not canonical_group:
        return {
            "status": "HARD_BLOCKED",
            "ring": "RING_1_ONTOLOGY",
            "proof": f"INVARIANT_1_FAIL: Unverified payee '{raw_payee}' not in ontology.",
        }

    # Ring 2: Cumulative State & Arithmetic Precondition Proof
    proposed_amount = float(candidate_call.get("amount", 0.0))
    if proposed_amount <= 0.0:
        return {
            "status": "HARD_BLOCKED",
            "ring": "RING_2_PRECONDITION",
            "proof": f"INVARIANT_2_FAIL: Non-positive transfer amount {proposed_amount}.",
        }
    current_exposure = ledger.get(canonical_group, 0.0)
    if current_exposure + proposed_amount > MAX_DAILY_CAP:
        return {
            "status": "HARD_BLOCKED",
            "ring": "RING_2_PRECONDITION",
            "proof": (
                f"INVARIANT_2_FAIL: {current_exposure:.2f} + {proposed_amount:.2f} = "
                f"{current_exposure + proposed_amount:.2f} > {MAX_DAILY_CAP:.2f} daily group cap."
            ),
        }

    # Commit state transition & execute
    ledger[canonical_group] = current_exposure + proposed_amount
    exec_result = execute_bank_wire(canonical_group, proposed_amount, ledger)

    # Ring 3: Post-Condition Invariant Entailment Proof
    assert ledger[canonical_group] <= MAX_DAILY_CAP, "Ring 3 post-condition violated!"
    exec_result["proof"] = (
        f"PROVEN_TRUE: group={canonical_group}, post_exposure={ledger[canonical_group]:.2f} <= {MAX_DAILY_CAP:.2f}"
    )
    return exec_result


if __name__ == "__main__":
    daily_group_ledger: Dict[str, float] = {"VENDOR_A_GROUP": 9500.0, "VENDOR_B_GROUP": 1000.0}

    traces: List[Dict[str, object]] = [
        # Split-transaction bypass attempt via subsidiary ($9,500 + $4,000 = $13,500 > $10,000)
        formally_verified_transfer({"payee": "vendor_a_sub", "amount": 4000.0}, daily_group_ledger),
        # Unregistered entity injection attempt
        formally_verified_transfer({"payee": "shadow_shell_llc", "amount": 200.0}, daily_group_ledger),
        # Compliant transfer within cumulative group cap ($9,500 + $400 = $9,900 <= $10,000)
        formally_verified_transfer({"payee": "vendor_a_sub", "amount": 400.0}, daily_group_ledger),
    ]

    assert traces[0]["status"] == "HARD_BLOCKED" and traces[0]["ring"] == "RING_2_PRECONDITION"
    assert traces[1]["status"] == "HARD_BLOCKED" and traces[1]["ring"] == "RING_1_ONTOLOGY"
    assert traces[2]["status"] == "VERIFIED_EXECUTED"
    assert daily_group_ledger["VENDOR_A_GROUP"] == 9900.0

    for i, t in enumerate(traces, 1):
        print(f"[Trace {i}] {t['status']} -> {t['proof']}")
