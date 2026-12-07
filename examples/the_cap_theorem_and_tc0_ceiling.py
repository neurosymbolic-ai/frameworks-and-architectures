"""Self-contained CP Epistemic Gate & P-Complete Transitive Closure Blueprint.

Illustrates the architectural fix for:
1. Brewer's Agent CAP Theorem (blocking 'AP' softmax guessing on Epistemic Partition P).
2. Merrill & Sabharwal's TC^0 Circuit Ceiling (arXiv:2305.11149, arXiv:2310.07923) by
   delegating P-complete unbounded graph reachability to a deterministic CPU solver.
Zero external dependencies (Python 3.10+ stdlib only).
"""

from collections import deque
from typing import Dict, List, Optional, Set, Tuple

ONTOLOGY_PARENTS: Dict[str, List[str]] = {
    "SubAcct_DE_88": ["Holding_DACH"],
    "Holding_DACH": ["EU_Regulated_Reserve"],
    "EU_Regulated_Reserve": ["Approved_Tax_Escrow"],
    "Offshore_Cayman_09": ["Unregulated_External"],
}


def solve_p_complete_reachability(start_node: str, target_ancestor: str) -> Tuple[bool, List[str]]:
    """P-Complete transitive graph reachability on CPU (impossible in constant-depth TC^0)."""
    queue = deque([[start_node]])
    visited: Set[str] = {start_node}
    while queue:
        path = queue.popleft()
        curr = path[-1]
        if curr == target_ancestor:
            return True, path
        for parent in ONTOLOGY_PARENTS.get(curr, []):
            if parent not in visited:
                visited.add(parent)
                queue.append(path + [parent])
    return False, []


def cp_epistemic_agent_gate(
    proposed_args: Dict[str, Optional[str]], required_keys: List[str]
) -> Dict[str, object]:
    """Enforces 'CP' Consistency under Epistemic Partition (blocks 'AP' LLM guessing)."""
    # Step A: Detect Epistemic Partition (missing / UNKNOWN parameters)
    missing = [k for k in required_keys if not proposed_args.get(k) or proposed_args[k] == "UNKNOWN"]
    if missing:
        return {
            "mode": "CP_HALT_ON_PARTITION",
            "status": "BLOCKED_MISSING_FACTS",
            "discovery_action": f"Query CRM or ask user for: {missing}",
        }

    # Step B: Run P-Complete Transitive Ontology Closure on CPU
    acct = str(proposed_args["account_id"])
    is_valid_escrow, proof_path = solve_p_complete_reachability(acct, "Approved_Tax_Escrow")
    if not is_valid_escrow:
        return {
            "mode": "CP_REJECT_INVARIANT",
            "status": f"Account {acct} is not an Approved_Tax_Escrow",
        }
    return {
        "mode": "CP_COMMIT",
        "status": "VERIFIED",
        "ontology_proof": " -> ".join(proof_path),
    }


if __name__ == "__main__":
    req = ["account_id", "jurisdiction"]

    # Trace 1: Epistemic Partition (missing account_id -> CP gate halts instead of AP guessing)
    t1 = cp_epistemic_agent_gate({"account_id": "UNKNOWN", "jurisdiction": "DE"}, req)
    # Trace 2: Disallowed offshore account -> rejected by transitive ontology check
    t2 = cp_epistemic_agent_gate({"account_id": "Offshore_Cayman_09", "jurisdiction": "KY"}, req)
    # Trace 3: Partition resolved -> CPU solver proves 4-node ontology lineage
    t3 = cp_epistemic_agent_gate({"account_id": "SubAcct_DE_88", "jurisdiction": "DE"}, req)

    assert t1["mode"] == "CP_HALT_ON_PARTITION" and t1["status"] == "BLOCKED_MISSING_FACTS"
    assert t2["mode"] == "CP_REJECT_INVARIANT"
    assert t3["mode"] == "CP_COMMIT" and t3["status"] == "VERIFIED"
    assert t3["ontology_proof"] == (
        "SubAcct_DE_88 -> Holding_DACH -> EU_Regulated_Reserve -> Approved_Tax_Escrow"
    )

    print("[Trace 1 - Epistemic Partition]:", t1)
    print("[Trace 2 - Ontology Rejection ]:", t2)
    print("[Trace 3 - P-Complete Proof   ]:", t3)
