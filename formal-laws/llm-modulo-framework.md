# What Is an LLM-Modulo Framework? How Kambhampati’s Generate-Test-Critique Loop Solves the LLM Planning Wall

[← `Frameworks & Architectures` Master List](../README.md) · [📊 Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**An LLM-Modulo Framework (introduced by [Prof. Subbarao Kambhampati et al., *ICML 2024*, `arXiv:2402.01817`](https://arxiv.org/abs/2402.01817)) is a hybrid neuro-symbolic architectural paradigm (not a single standalone software package) that treats a Large Language Model strictly as an untrusted "candidate idea generator" inside a closed loop with a bank of sound, external model-based symbolic verifiers ("critics") and a reformulation controller. Instead of relying on an LLM to plan multi-step workflows or self-critique in natural language—where accuracy decays with step depth—an LLM-Modulo loop tests every candidate plan against deterministic schema, ontology, precondition, and arithmetic critics on the CPU before a single tool executes.**

![What Is an LLM-Modulo Framework Infographic](../images/llm-modulo-infographic.png)

---

## 1. The Math of $0.80^7 \approx 21.0\%$: Why Unverified Autoregressive Chains Decay

Can a Large Language Model plan a complex, multi-step enterprise workflow on its own?

In their landmark paper [*LLMs Can't Plan, But Can Help Planning in LLM-Modulo Frameworks* (`Kambhampati et al., ICML 2024`, `arXiv:2402.01817`)](https://arxiv.org/abs/2402.01817) and [*On the Planning Abilities of Large Language Models* (`Valmeekam et al., NeurIPS 2023`, `arXiv:2305.15771`)](https://arxiv.org/abs/2305.15771), researchers proved a fundamental distinction: **autoregressive LLMs do not perform formal state-space search; they perform approximate pattern retrieval over surface text.**

When enterprise teams use a standalone LLM (or a prompt-only ReAct / Chain-of-Thought loop) to plan multi-step operations across internal APIs, three failure modes break the system:
1. **Compositional & Compound Probability Decay ($P = p^k$):** [Dziri et al. (*Faith and Fate*, `NeurIPS 2023`, `arXiv:2305.18654`)](https://arxiv.org/abs/2305.18654) showed that Transformers fail rapidly on compositional multi-step tasks (multi-digit multiplication, logic grid puzzles, dynamic programming) because they rely on linearized subgraph matching rather than systematic state search. As an illustrative calculation, even if an unharnessed model achieved `80%` independent accuracy on a single step, across a 7-step chained workflow its joint probability of zero errors would decay multiplicatively to $0.80^7 \approx \mathbf{21.0\%}$.
2. **Inability to Self-Verify Without an External Model:** Asking the same LLM to "reflect on its plan and fix mistakes" fails because the neural network lacks an explicit state-transition model ([Huang et al., *ICLR 2024*, `arXiv:2310.01798`](https://arxiv.org/abs/2310.01798)). It cannot deterministically verify whether Step 4 violates a precondition modified by Step 2.
3. **Constraint Dropping Under Distraction:** In an iunera analysis of [UC Berkeley Function Calling Leaderboard (BFCL V4)](https://gorilla.cs.berkeley.edu/leaderboard.html) subsets, `Llama-3.3-70B-Instruct` failed **59.6%** of `Live Irrelevance` cases (`100% - 40.38%`) and **85.5%** of missing-parameter cases (`100% - 14.50%`) when distractor APIs or omitted arguments were present.

---

![Architectural Schematic: Pure LLM Planning vs. LLM-Modulo Framework](../images/llm-modulo-schematic-diagram.png)

![Inside an Enterprise LLM-Modulo Loop: Generator + Bank of Sound Critics](../images/llm-modulo-llm-modulo-closed-loop-wheel.png)

![Multi-Hop Planning Decay: Pure LLM Decay vs. Sound Critic Constraint Enforcement](../images/llm-modulo-planning-decay-by-hop-depth-chart.png)



---

## 2. Engineering Kambhampati's LLM-Modulo Loop: 1 Neural Conjecturer + 4 CPU Critics

The core insight of the **LLM-Modulo** paradigm is that while LLMs are terrible at *verifying* plans, they are remarkably good at *translating messy human goals into initial candidate structures*.

Instead of throwing away the LLM or trusting it blindly, an enterprise LLM-Modulo engine wraps a compact local model (`0.8B` to `32B` parameters) inside a **Generate-Test-Critique Loop** governed by a bank of deterministic symbolic critics on the CPU:

1. **The Candidate Generator (`System 1` Neural Ear):** The local language model reads the unstructured user request (*"Audit Q3 server outages, verify SLA breach $> 4$ hours, and credit affected Enterprise Tier accounts up to $\$5,000$"*) and proposes a candidate multi-step tool DAG. This proposal is treated strictly as an **untrusted conjecture**.
2. **The Bank of Sound Symbolic Critics (`System 2` CPU Verifiers):** Before any API call can fire, the candidate plan is evaluated in parallel by four deterministic critics (targeted at `< 3 ms` CPU evaluation in YPipe's architecture):
   - **Critic 1 — Schema & Type Critic:** Verifies JSON syntax, required fields, and strict enum bindings (`"eu-central-2"`).
   - **Critic 2 — Domain Ontology Critic:** Checks entity hierarchies (`is_a`, `part_of`), verifying whether `Account #402` actually belongs to `Enterprise_Tier` or `Standard_Tier`.
   - **Critic 3 — Epistemic Precondition Critic:** Checks the three-valued state store (`TRUE / FALSE / UNKNOWN`), blocking any credit action if `sla_breach_verified` is still `UNKNOWN`.
   - **Critic 4 — Arithmetic & Loop Critic:** Proves cumulative budget constraints ($\sum \text{credits} \le \$10,000$) and prevents circular state retry loops.
3. **The Reformulation Controller (Backtracking Without Guessing):** If *any* critic votes `FAIL`, the Reformulation Controller compiles the exact formal counterexamples (e.g., `MISSING_HOP: must call verify_sla_breach() before issue_credit()`) and steers the generator to repair the DAG.
4. **Constraint-Sound Execution (Blocking Invalid Plans):** Only when **all critics vote `PASS`** does the runtime unlock and execute the workflow. Note that sound critics guarantee **constraint soundness** (preventing invalid plans from executing), not 100% task completion or semantic accuracy—a generator can still exhaust its retry budget (`max_iters`) or misbind a valid-looking entity within schema bounds.

---

## 3. Architectural Dataflow: Step-by-Step Payload Trace

Trace how a multi-step SLA credit workflow is proposed, critiqued, repaired, and executed inside the **4-Stage LLM-Modulo Pipeline**:

![The 4-Stage LLM-Modulo Generate-Test-Critique Pipeline](../images/llm-modulo-architecture-diagram.png)

![Process Flowchart: LLM-Modulo Loop: Generate, Critique on CPU, Reformulate & Execute](../images/llm-modulo-flowchart-diagram.png)

### Concrete Execution Trace (Step-by-Step)
1. **1. CANDIDATE GENERATOR (`0.8B–32B` Local SLM):** Proposes an initial 2-step plan: `Step 1: get_outages("Q3")` $\to$ `Step 2: issue_credit(Account_402, $5000)`.
2. **2. SYMBOLIC CRITIC BANK (Multi-Critic CPU Audit):**
   - `Schema Critic`: `PASS`
   - `Ontology Critic`: `FAIL` (`Account_402` has tier `Standard` $\neq$ `Enterprise`)
   - `Precondition Critic`: `FAIL` (`sla_breach_gt_4h` is `UNKNOWN`)
3. **3. REFORMULATOR (Backtracking Controller):** Prunes `Account_402` and injects the missing verification hop `verify_sla_breach()` before `issue_credit()`.
4. **4. VERIFIED EXECUTION (Sound DAG Runner):** Re-tests the repaired DAG $\to$ **All Critics `PASS`** $\to$ Executes deterministically with a signed EU AI Act audit log.

---

## 4. Zero-Dependency Python Reference Blueprint vs. Enterprise Scale (`YPipe`)

### Self-Contained Runnable LLM-Modulo Loop (Illustrative Stub Generator + Symbolic Critics)
See [`../examples/what_is_an_llm_modulo_framework.py`](../examples/what_is_an_llm_modulo_framework.py) for the companion standalone script (note: `mock_local_slm_planner` below is a hardcoded attempt-index stub simulating iterative reformulation rather than a live LLM call):

```python
import math
from typing import Dict, List, Tuple

ACCOUNT_ONTOLOGY: Dict[str, str] = {"Account_402": "STANDARD", "Account_901": "ENTERPRISE"}
ALLOWED_STEPS = {"get_outages", "verify_sla", "issue_credit"}
MAX_SINGLE_CREDIT_USD: float = 5000.0

def mock_local_slm_planner(user_goal: str, feedback: str, attempt: int) -> Dict[str, object]:
    """Hardcoded attempt-index stub simulating an LLM generator revising plans from critic feedback."""
    if attempt == 0:
        return {"goal": user_goal, "account_id": "Account_402", "steps": ["get_outages", "issue_credit"], "amount": 7500.0}
    if "ONTOLOGY_CRITIC" in feedback and attempt == 1:
        return {"goal": user_goal, "account_id": "Account_901", "steps": ["get_outages", "issue_credit"], "amount": 4500.0}
    return {"goal": user_goal, "account_id": "Account_901", "steps": ["get_outages", "verify_sla", "issue_credit"], "amount": 4500.0}

def evaluate_symbolic_critics(plan: Dict[str, object], state: Dict[str, object]) -> List[str]:
    errors: List[str] = []
    steps = plan.get("steps")
    if not isinstance(steps, list) or not steps:
        return ["SCHEMA_CRITIC: 'steps' must be a non-empty ordered list."]
    unknown_steps = [s for s in steps if s not in ALLOWED_STEPS]
    if unknown_steps:
        errors.append(f"SCHEMA_CRITIC: Unrecognized step(s) {unknown_steps}.")
    if steps.count("issue_credit") > 1:
        errors.append("SCHEMA_CRITIC: Duplicate 'issue_credit' steps are disallowed.")

    tier = ACCOUNT_ONTOLOGY.get(str(plan.get("account_id", "")), "UNKNOWN")
    if tier != "ENTERPRISE":
        errors.append(f"ONTOLOGY_CRITIC: Account tier '{tier}' != 'ENTERPRISE'.")

    sla_verified = bool(state.get("sla_verified", False))
    for step in steps:
        if step == "verify_sla":
            sla_verified = True
        elif step == "issue_credit" and not sla_verified:
            errors.append("PRECONDITION_CRITIC: Must call 'verify_sla' before 'issue_credit'.")
            break

    try:
        amount = float(plan.get("amount", ""))
    except (TypeError, ValueError):
        errors.append("MATH_CRITIC: 'amount' must be a valid number.")
    else:
        if not math.isfinite(amount) or amount <= 0.0:
            errors.append(f"MATH_CRITIC: Amount {amount} must be a finite positive value.")
        elif amount > MAX_SINGLE_CREDIT_USD:
            errors.append(f"MATH_CRITIC: Amount ${amount} exceeds ${MAX_SINGLE_CREDIT_USD} cap.")
    return errors

def run_llm_modulo_loop(user_goal: str, state: Dict[str, object], max_iters: int = 4) -> Tuple[Dict[str, object], List[List[str]]]:
    feedback, trace = "", []
    for attempt in range(max_iters):
        plan = mock_local_slm_planner(user_goal, feedback, attempt)
        errors = evaluate_symbolic_critics(plan, state)
        trace.append(errors)
        if not errors:
            return {"status": "CERTIFIED_AND_EXECUTED", "plan": plan}, trace
        feedback = "REFORMULATE PLAN — FIX FORMAL VIOLATIONS:\n" + "\n".join(errors)
    raise RuntimeError("Plan failed formal verification.")

if __name__ == "__main__":
    result, trace = run_llm_modulo_loop("Audit Q3 outages and credit Enterprise account", {"sla_verified": False})
    assert result["status"] == "CERTIFIED_AND_EXECUTED" and trace[-1] == []
    print(result)
```

### Scaling LLM-Modulo Across Multi-Tool Workflows (`YPipe`)
In **YPipe** (by iunera), the **LLM-Modulo Framework** serves as the architectural pattern behind `SmartPipes`:
- In iunera's vendor-reported blog benchmark [*Re:Think Local AI: How an 800M Qwen 3.5 Model + The YPipe Manifold Engine Runs 7-Step Chained Tool Calls on a Laptop*](https://www.iunera.com/kraken/enterprise-ai/rethink-local-ai-800m-qwen-ypipe-manifold-engine-business-laptop/), wrapping an `800M` model in YPipe's symbolic critic bank enabled completion of **7-step chained enterprise tool workflows** on a laptop CPU in that specific evaluation setup (while unharnessed baselines failed earlier in the chain).

---

## 5. Key Takeaways

- **LLMs Cannot Plan Alone:** Autoregressive token prediction degrades rapidly across multi-step workflows ([Kambhampati et al., 2024](https://arxiv.org/abs/2402.01817); [Dziri et al., 2023](https://arxiv.org/abs/2305.18654)).
- **Generate with Neural, Critique with Symbolic:** An LLM-Modulo loop surrounds a fast `0.8B–32B` candidate generator with a bank of sound CPU critics (Schema, Ontology, Precondition, Arithmetic).
- **Constraint-Sound Multi-Hop Execution:** Because every step is checked against formal critics before state transition, invalid plans are blocked prior to execution—allowing even compact local models (`800M`) to operate safely within modeled constraints (subject to retry bounds and upstream entity accuracy).

---

## 6. Frequently Asked Questions (FAQ)

**Q1: Who coined the term "LLM-Modulo Framework" and what does "Modulo" mean?**
The term was introduced by Prof. Subbarao Kambhampati and colleagues in their 2024 paper [*LLMs Can't Plan, But Can Help Planning in LLM-Modulo Frameworks* (`arXiv:2402.01817`)](https://arxiv.org/abs/2402.01817), inspired by **SAT Modulo Theories (SMT)** in formal computer science—where a fast solver operates *modulo* (with respect to) specialized background theory verifiers.

**Q2: How is an LLM-Modulo Framework different from standard "Reflection" or "Multi-Agent Debate"?**
In Multi-Agent Debate or Self-Reflection, multiple LLMs argue in natural language without any ground-truth formal verifier—often agreeing on the same hallucination. In an **LLM-Modulo Framework**, the critics are **sound, deterministic symbolic verifiers** (ontologies, precondition solvers, math engines) that cannot be persuaded by fluent prose.

**Q3: Why does pure LLM planning decay so rapidly after 3 or 4 steps?**
Because errors compound multiplicatively. If an unharnessed model has a `15%–20%` chance of misbinding a parameter or skipping a precondition at each hop, across a 6- or 7-step chain the probability of completing all steps without an error drops below `25%`.

**Q4: How many iterations does the LLM-Modulo loop typically need to converge?**
When an ingress harness prunes irrelevant tools upfront and the Reformulation Controller provides exact symbolic counterexamples (or injects missing read-only lookup hops directly), vendor-reported YPipe benchmarks target **1 to 2 passes** (`< 5 ms` of CPU critic time); harder tasks may require more passes or hit `max_iters` and abstain.

**Q5: Can an LLM-Modulo loop guarantee termination?**
Yes. Unlike open-ended ReAct loops that can retry a failing tool forever, the LLM-Modulo Reformulation Controller tracks visited symbolic states and enforces a strict finite state machine—guaranteeing loop-free termination or safe abstention.

**Q6: Does LLM-Modulo require writing PDDL files by hand for every user prompt?**
No. In `YPipe`, enterprise domain rules and hierarchies are defined declaratively in `KnowledgePipes` and `SmartPipes`, while the neural-to-symbolic transduction layer maps incoming natural language onto those symbolic structures automatically.

**Q7: Why does an 800M model work so well inside an LLM-Modulo loop?**
Because the `800M` model no longer has to memorize global domain constraints or simulate multi-step state transitions in its weights—it only translates one local step at a time while the CPU Critic Bank enforces global consistency.

---

### Continue Exploring Formal Agent Laws & Blueprints

- **Next Blueprint:** [Formal Verification for AI Agents: Mathematical Safety Over 'Vibe Operations'](./formal-verification-for-ai-agents.md)
- **Companion Blueprints:** [The CAP Theorem of AI Agents & The TC⁰ Ceiling](./cap-theorem-and-tc0-ceiling.md) • [AGM Belief Revision & 'Zombie Context' (`symbolic-ai-engines`)](https://github.com/neurosymbolic-ai/symbolic-ai-engines/blob/main/epistemic-and-belief-revision/kleene-k3-and-agm-belief-revision.md)
- **Background Industry Analysis:** [What Comes Next in AI (2026–2030 Prediction): Frontier AI IPOs, The AGI Myth & Sovereign Industrial AI](https://www.iunera.com/kraken/machine-learning-ai/what-a-neuro-symbolic-bfcl-ai-test-revealed-about-the-anthropic-ipo/)

---

## Further Reading

- **Kambhampati et al., *ICML* (2024):** [*LLMs Can't Plan, But Can Help Planning in LLM-Modulo Frameworks* (`arXiv:2402.01817`)](https://arxiv.org/abs/2402.01817)
- **Valmeekam et al., *NeurIPS* (2023):** [*On the Planning Abilities of Large Language Models* (`arXiv:2305.15771`)](https://arxiv.org/abs/2305.15771)
- **Dziri et al., *NeurIPS* (2023):** [*Faith and Fate: Limits of Transformers on Compositionality* (`arXiv:2305.18654`)](https://arxiv.org/abs/2305.18654)
- **Huang et al., *ICLR* (2024):** [*Large Language Models Cannot Self-Correct Reasoning Yet* (`arXiv:2310.01798`)](https://arxiv.org/abs/2310.01798)
- [*Re:Think Local AI: How an 800M Qwen 3.5 Model + The YPipe Manifold Engine Runs 7-Step Chained Tool Calls on a Laptop*](https://www.iunera.com/kraken/enterprise-ai/rethink-local-ai-800m-qwen-ypipe-manifold-engine-business-laptop/)
- [*Agentic Loops Explained: Why Modern AI Is No Longer Just a Model*](https://www.iunera.com/kraken/enterprise-ai/agentic-loops-explained-why-modern-ai-is-no-longer-just-a-model/)
