# AlphaGeometry2 & DDAR2: Closed-Axiom Deductive Closure and Auxiliary Construction Search

[← `Frameworks & Architectures` Master List](../README.md) · [📊 Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Euclidean Olympiad geometry exposes a fundamental boundary of standalone autoregressive reasoning: proving a theorem often hinges on inventing an exogenous auxiliary construction (a point, line, or circle not present in the premise) before executing dozens of exact algebraic and relational deductions. **[AlphaGeometry2](https://arxiv.org/abs/2502.03544)** (Chervonyi et al., Google DeepMind, 2025; building on [Trinh et al., *Nature* 2024](https://www.nature.com/articles/s41586-023-06747-5) and [`google-deepmind/alphageometry`](https://github.com/google-deepmind/alphageometry)) solved **84% (42/50)** of formalized International Mathematical Olympiad (IMO 2000–2024) geometry problems—surpassing the average human IMO gold medalist—by interleaving a C++ deductive-algebraic closure engine (`DDAR2`) with a Gemini Mixture-of-Experts (MoE) auxiliary proposer trained on 300 million synthetic proofs.

---

## Architectural Mechanics

AlphaGeometry2 operationalizes [Henry Kautz's](https://arxiv.org/abs/2205.05863) interleaved **`Symbolic[Neuro]`** loop across four tightly engineered subsystems:

1. **Expanded Formal Geometric DSL (`88%` IMO Coverage):** Extends the AlphaGeometry 1 domain-specific language from `66%` to `88%` coverage of IMO 2000–2024 geometry problems by incorporating locus (moving-point) predicates, linear equations over angles/ratios/distances, and non-constructive problem specifications.
2. **C++ `DDAR2` Symbolic Closure Engine (`~300×` Speedup):** Combines a forward-chaining **Deductive Database (DD)** over geometric Horn clauses (congruent triangles, cyclic quadrilaterals, parallel lines) with **Algebraic Reasoning (AR)** via Gaussian elimination over linear angle, ratio, and segment equations, plus support for "double points" (coincident point disambiguation). Re-implemented in C++, `DDAR2` computes deductive fixpoints ~**300× faster** than the Python `DD+AR` implementation in v1.
3. **Synthetic-Only Gemini MoE Proposer (`300M` Theorems):** Trained from scratch on 300 million synthetic proof traces extracted by traceback from random diagram closures (zero human proof demonstrations), the neural model is invoked *only* when `DDAR2` reaches saturation without deriving the goal predicate—proposing candidate auxiliary points (e.g., `x : on_circle x o a, on_line x b c`).
4. **SKEST (Shared Knowledge Ensemble of Search Trees):** Multiple parallel beam-search workers with diverse temperatures and prompt configurations share proved intermediate facts asynchronously via a central knowledge database, accelerating hard multi-construction proofs.

![Closed-axiom Euclidean deduction in AlphaGeometry2 (Gemini + DDAR2 + SKEST) contrasted with open-world runtime verification](../images/alphageometry2-ddar2-kautz-spectrum.png)

---

## Reference Algorithmic Loop (`DDAR2` + `SKEST` Blueprint)

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class GeometricState:
    premises: frozenset[str]   # Formal DSL predicates, e.g., "cong a b c d", "cyclic a b c d"
    goal: str                  # Target predicate, e.g., "perp a h b c"

def alphageometry2_solve(initial: GeometricState, ddar2_cpp, gemini_proposer, shared_kb: set[str], max_depth: int = 8) -> list[str] | None:
    """Interleaved Symbolic[Neuro] search with shared lemma knowledge (SKEST pattern)."""
    beam: list[tuple[float, GeometricState]] = [(0.0, initial)]

    for _depth in range(max_depth):
        next_beam: list[tuple[float, GeometricState]] = []
        for log_prob, state in beam:
            # System 2: Exhaustive deterministic C++ DD + Gaussian AR closure (~ms)
            saturated_facts, proof_trace = ddar2_cpp.saturate(state.premises | shared_kb)
            shared_kb.update(saturated_facts & ddar2_cpp.reusable_lemmas(initial.premises))
            if state.goal in saturated_facts:
                return ddar2_cpp.extract_minimal_proof(proof_trace, state.goal)

            # System 1: Neural proposer emits top-k auxiliary constructions only on saturation
            for aux_clause, token_logp in gemini_proposer.propose_auxiliary(saturated_facts, state.goal, k=16):
                if ddar2_cpp.is_well_formed(aux_clause, saturated_facts):
                    expanded = GeometricState(saturated_facts | {aux_clause}, state.goal)
                    next_beam.append((log_prob + token_logp, expanded))

        beam = sorted(next_beam, key=lambda item: item[0], reverse=True)[:64]
    return None
```

---

## Multi-Axis Architecture Scorecard

| Evaluation Axis | AlphaGeometry2 (`DDAR2` + Gemini MoE + `SKEST`) | Standalone `DDAR2` (Pure Symbolic) | Open-World Neuro-Symbolic Tool Runtime Baseline |
| :--- | :--- | :--- | :--- |
| **Kautz Taxonomy Type (1–6)** | **Type 2 / Type 6 (`Symbolic[Neuro]`)** — exact deductive-algebraic closure invoking neural construction proposals on stall | **Pure Symbolic** — forward-chaining Horn rules + Gaussian elimination over angle/ratio matrices | **Type 3 / Type 6 (`Neuro ⇄ Symbolic`)** — neural semantic parsing + deterministic precondition & SQL/ontology verification |
| **Time / Compute Complexity** | $O(W \cdot B \cdot D \cdot C_{\text{DDAR2}})$ across $W$ `SKEST` trees, beam $B$, depth $D$; polynomial $O(P^4)$ per `DDAR2` point-set closure | Polynomial $O(P^k)$ forward saturation + $O(M^3)$ Gaussian elimination over $M$ linear equations; incomplete without auxiliary points | $O(1)$ span grounding + $O(\|R\|)$ constraint check + indexed relational lookup per turn |
| **Retraining / Weight-Update Cost** | Massive upfront pretraining (`300M` synthetic theorems on TPU pods); Euclidean axioms are timeless and never change | Zero training cost; rules are compiled C++ Horn deductions and linear algebra routines | **Zero-retrain**; mutating relational tables, domain ontologies, and tool schemas update at runtime |
| **CPU / GPU Hardware Footprint** | Multi-TPU / multi-GPU cluster for parallel `SKEST` Gemini MoE beams + multi-core CPU threads for `DDAR2` | Single modern CPU core (`< 500 MB` RAM) | Standard CPU (`15–250 W`) running `800M–32B` models + [`22.0 ms/doc` INT8 ONNX](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor) |
| **Typical Inference Latency** | Seconds for 1-auxiliary-point theorems up to IMO contest budgets (`~1.5 hours`) for deep `SKEST` ensembles | Milliseconds to low seconds per diagram saturation (~`300×` faster than Python `DD+AR`) | Milliseconds to low seconds for interactive tool/database verification (`YPipe Manifold Engine`, [`BFCL V4`](https://gorilla.cs.berkeley.edu/leaderboard.html)) |
| **Production Fit & Trade-offs** | SOTA (`84%` IMO 2000–2024) for formal Euclidean theorem discovery; requires pre-formalized DSL inputs and closed timeless axioms | Fast deterministic verifier and synthetic data generator; stalls whenever a proof requires exogenous auxiliary points | Optimal for mutable enterprise state (SQL ledgers, clinical ontologies, governed APIs) where inputs arrive unstructured |

---

## Engineering Trade-Offs & Limitations

* **Closed Timeless Axioms vs. Open Mutable Worlds:** AlphaGeometry2 succeeds because Euclidean axioms are complete, side-effect-free, and invariant—enabling `300M` synthetic training proofs without human labels. Real-world operational domains exhibit continuously mutating databases and external side effects where failed actions cannot be rolled back like discarded beam branches.
* **Auto-Formalization Gap:** Even at `88%` DSL coverage, translating natural-language problem prose into error-free formal predicates remains an external failure surface distinct from `DDAR2` deduction.

## Primary References

* Yuri Chervonyi et al., *"Gold-medalist Performance in Solving Olympiad Geometry with AlphaGeometry2"*, Google DeepMind, 2025: https://arxiv.org/abs/2502.03544
* Trieu H. Trinh, Yuhuai Wu, Quoc V. Le, He He, Thang Luong, *"Solving olympiad geometry without human demonstrations"*, *Nature* 625, 476–482 (2024): https://www.nature.com/articles/s41586-023-06747-5
* AlphaGeometry Open-Source Repository: https://github.com/google-deepmind/alphageometry
* Henry Kautz, *"The Third AI Summer: AAAI Robert S. Engelmore Memorial Lecture"*, *AI Magazine* 43(1), 2022: https://arxiv.org/abs/2205.05863
