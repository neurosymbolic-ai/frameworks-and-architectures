# PSALM-V: Interactive PDDL Domain Induction and Classical Symbolic Planning

[← `Frameworks & Architectures` Master List](../README.md) · [📊 Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Classical STRIPS/PDDL planners such as **[Fast Downward](https://github.com/aibasel/downward)** ([Helmert, JAIR 2006 / arXiv:1109.6051](https://arxiv.org/abs/1109.6051)) guarantee sound, multi-step action sequences once a complete `domain.pddl` and `problem.pddl` exist, yet fail in partially observed environments where action preconditions and effects are initially unknown. Conversely, standalone VLMs/LLMs drift over long state horizons. **[PSALM-V](https://arxiv.org/abs/2506.20097)** (*Automating Symbolic Planning in Interactive Visual Environments with Large Language Models*, University of Southern California, 2025; [psalmv.github.io](https://psalmv.github.io/)) bridges both paradigms by maintaining a tree-structured belief over candidate PDDL domains, invoking Fast Downward for exact search, and refining preconditions from execution failures.

---

## Architectural Mechanics

PSALM-V implements a closed-loop **Type 6 (`Neuro ⇄ Symbolic`)** inductive-planning cycle across four stages:

1. **Visual-to-PDDL Problem Grounding:** From RGB observations and a natural-language goal, a VLM/LLM extracts object instances, initial state literals (`init`), and goal predicates (`goal`) into a valid `problem.pddl` specification.
2. **Tree-Structured Domain Belief Maintenance:** Rather than trusting a single LLM-generated `domain.pddl`, PSALM-V maintains a belief tree where nodes represent competing hypotheses for action `:parameters`, `:precondition`, and `:effect` clauses.
3. **Exact Classical Planning (`Fast Downward`):** Sampling a candidate domain node from the belief tree, PSALM-V invokes Fast Downward ($A^*$ with landmark-cut or FF heuristics) to synthesize a provably consistent action plan under that hypothesized domain.
4. **Failure-Driven Semantics Refinement:** When executing step $a_t$ in the simulator or physical robot fails—even without explicit simulator error strings—PSALM-V compares pre/post visual states, diagnoses missing preconditions (e.g., `(not (holding ?other))` or `(open ?receptacle)`), and expands its belief tree. On partially observed **ALFRED** benchmarks, this lifts task completion from `37%` (standalone Claude-3.7) to **`74%`**, while also generalizing across **RTFM**, **Overcooked-AI**, and real-world **Franka Panda** `BlocksWorld` manipulation.

![PSALM-V embodied trial-and-error PDDL induction loop contrasted with pre-execution enterprise precondition enforcement](../images/psalm-v-pddl-loop.png)

---

## Reference PDDL Belief-Refinement & Planner Loop

```python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class PDDLActionSchema:
    name: str
    preconditions: frozenset[str]
    add_effects: frozenset[str]
    del_effects: frozenset[str]

def forward_strips_plan(init: frozenset[str], goal: frozenset[str], actions: list[PDDLActionSchema]) -> list[str] | None:
    """Minimal BFS STRIPS planner standing in for Fast Downward over grounded schemas."""
    queue: list[tuple[frozenset[str], list[str]]] = [(init, [])]
    visited = {init}
    while queue:
        state, plan = queue.pop(0)
        if goal.issubset(state):
            return plan
        for act in actions:
            if act.preconditions.issubset(state):
                nxt = (state - act.del_effects) | act.add_effects
                if nxt not in visited:
                    visited.add(nxt)
                    queue.append((nxt, plan + [act.name]))
    return None

def refine_action_on_failure(schema: PDDLActionSchema, missing_precond: str) -> PDDLActionSchema:
    """PSALM-V belief-tree update: tighten action preconditions after an observed transition fault."""
    return replace(schema, preconditions=schema.preconditions | {missing_precond})
```

---

## Multi-Axis Architecture Scorecard

| Evaluation Axis | PSALM-V (VLM/LLM + Belief Tree + Fast Downward) | Classical PDDL (`Fast Downward` Standalone) | Pre-Execution Declarative Tool Gate Baseline |
| :--- | :--- | :--- | :--- |
| **Kautz Taxonomy Type (1–6)** | **Type 6 (`Neuro ⇄ Symbolic`)** — neural PDDL hypothesis induction + classical heuristic search + failure-driven belief revision | **Pure Symbolic** — heuristic state-space search ($A^*$, LAMA, FF) over hand-engineered PDDL | **Type 3 / Type 6 (`Neuro ⇄ Symbolic`)** — a priori precondition verification + schema-tuned tool calling |
| **Time / Compute Complexity** | $O(E_{\text{trials}} \cdot (C_{\text{VLM}} + C_{\text{FD}}))$; PSPACE-complete worst-case PDDL search per sampled belief node, typically milliseconds for $< 50$ objects | PSPACE-complete propositional STRIPS planning; sub-second in practice with `LAMA` heuristics on medium domains | $O(1)$ span grounding + $O(\|R\|)$ deterministic precondition gate *before* side-effecting calls |
| **Retraining / Weight-Update Cost** | **Zero weight updates**; learns symbolic PDDL action schemas online in discrete memory across episode rollouts | Zero training cost; requires manual PDDL domain engineering upfront | **Zero-retrain**; preconditions declared a priori via rules/manifests without live trial-and-error |
| **CPU / GPU Hardware Footprint** | Frontier VLM/LLM API or multi-GPU VLM server + single CPU core for C++ `Fast Downward` | Single CPU core (`< 256 MB` RAM for typical robotics task horizons) | Standard CPU (`15–250 W`) running compact `800M–32B` models + deterministic rule gates |
| **Typical Inference Latency** | `2–15 s` per VLM belief-refinement step + `10–200 ms` per Fast Downward call across multi-episode rollouts | `5–500 ms` per complete multi-step plan | `< 100 ms` symbolic precondition verification + local model tool selection (`YPipe Manifold Engine`, [`BFCL V4`](https://gorilla.cs.berkeley.edu/leaderboard.html)) |
| **Production Fit & Trade-offs** | High leverage (`37% → 74%` on ALFRED) in embodied simulators and reversible robotics where environment resets are safe; unsafe where failed actions cause irreversible harm | Optimal when domain physics/rules are 100% known and static; brittle under partial observability | Required for irreversible transactional domains (clinical dosing, financial ledgers, database writes) where preconditions must hold on attempt #1 |

---

## Engineering Trade-Offs & Limitations

* **Reversible vs. Irreversible Failure Cost:** Inductive PDDL discovery thrives when bumping into a locked cabinet or dropping a block on a tabletop yields low-cost diagnostic signal. In safety-critical or transactional software systems, executing an unverified action to discover its preconditions violates operational invariants—requiring upfront declarative preconditions rather than online failure induction.
* **Predicate Vocabulary Drift:** If the VLM omits a latent state variable (e.g., object temperature or permission scope) from its initial predicate vocabulary, Fast Downward cannot express the missing precondition until the belief tree re-prompts for vocabulary expansion.

## Primary References

* *PSALM-V: Automating Symbolic Planning in Interactive Visual Environments with Large Language Models*, University of Southern California, 2025: https://arxiv.org/abs/2506.20097
* PSALM-V Official Project Page & Benchmarks: https://psalmv.github.io/
* Malte Helmert, *"The Fast Downward Planning System"*, *Journal of Artificial Intelligence Research* 26, 191–246 (2006): https://arxiv.org/abs/1109.6051
* Fast Downward Classical Planner Repository: https://github.com/aibasel/downward
