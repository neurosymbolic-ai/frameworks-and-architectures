# AlphaProof & Lean 4: Dependent Type-Theory Kernel Verification and Test-Time RL Bounds

[← `Frameworks & Architectures` Master List](../README.md) · [📊 Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Natural-language Chain-of-Thought (CoT) reasoning in algebra and number theory suffers from silent logical leaps: a single invalid inequality invalidates an entire proof without syntactic warning. **[AlphaProof](https://deepmind.google/discover/blog/ai-solves-imo-problems-at-silver-medal-level/)** (Google DeepMind, 2024; Thomas Hubert et al., *Nature*, November 2025) paired an AlphaZero reinforcement learning loop and a Gemini auto-formalizer with the interactive theorem prover **[Lean 4](https://github.com/leanprover/lean4)** ([Moura & Ullrich, CADE 2021](https://lean-lang.org/papers/lean4.pdf)) and **[Mathlib4](https://github.com/leanprover-community/mathlib4)** to solve IMO 2024 problems P1, P2, and P6—achieving an Olympiad silver-medal score (`28/42` combined with AlphaGeometry2) with zero accepted logical hallucinations.

> **Architecture & Licensing Split:** **AlphaProof** itself is a **closed-source, proprietary** Google DeepMind neuro-symbolic RL + auto-formalizer system (no public repository or API). By contrast, the linked open-source components—**[Lean 4](https://github.com/leanprover/lean4)** and **[Mathlib4](https://github.com/leanprover-community/mathlib4)** (`Apache-2.0`)—are **100% pure symbolic** dependent type-theory proof-checking infrastructure with no neural component out-of-the-box.

---

## Architectural Mechanics

AlphaProof couples continuous neural tactic search with Lean 4's small, trusted dependent type-theory kernel (Calculus of Inductive Constructions):

1. **Large-Scale Auto-Formalization (`~80M` Statements):** Because human-written Lean proofs are scarce relative to natural-language mathematics, a fine-tuned Gemini network translated ~1 million informal math problems into ~80 million formal Lean 4 theorem declarations, creating a massive programmatic RL environment.
2. **AlphaZero Tactic-State Tree Search:** At each proof state (displaying typed hypotheses and open goals), a policy-value network proposes Lean 4 tactics (`intro`, `rw`, `linarith`, `omega`, `ring`, `induction`) and estimates proof completion probability while Lean 4's kernel deterministically computes exact successor goals or rejects ill-typed steps.
3. **Test-Time Reinforcement Learning (TTRL):** When tackling an unseen Olympiad conjecture (such as IMO 2024 P6), AlphaProof generates millions of related formal variations—generalizing, specializing, and decomposing sub-lemmas around the target theorem—and updates its weights *at test time* on newly proved local lemmas until the target proof closes.

![Log-scale compute and latency frontier comparing multi-day TPU Lean 4 proof search against millisecond CPU symbolic verification](../images/alphaproof-lean4-compute-log-scale.png)

---

## Pure Symbolic Lean 4 + Mathlib4 Verification Example

> **Note:** Because AlphaProof is proprietary with no public API or open-source release, the snippet below demonstrates **pure symbolic Lean 4 / Mathlib4 kernel typechecking only**.

```lean
import Mathlib.Tactic

/--
Formalizing an arithmetic invariant in Lean 4:
Every step is kernel-checked under dependent type theory; invalid rewrites fail typechecking.
-/
theorem weighted_covenant_bound
    (ebitda capex interest : ℝ)
    (h_int_pos : 0 < interest)
    (h_cov : 3 * interest ≤ ebitda - capex) :
    (3 : ℝ) ≤ (ebitda - capex) / interest := by
  -- Deterministic linear arithmetic + division congruence verified by the Lean 4 kernel
  rw [le_div_iff₀ h_int_pos]
  linarith

/-- Decidable finite precondition check compiled to native C via Lean 4's code generator -/
def checkDosageLimit (dailyMg maxMg : Nat) (contraindicated : Bool) : Bool :=
  (!contraindicated) && (dailyMg <= maxMg)

theorem dosage_gate_sound (d m : Nat) (c : Bool) :
    checkDosageLimit d m c = true → c = false ∧ d ≤ m := by
  simp [checkDosageLimit]
```

---

## Multi-Axis Architecture Scorecard

| Evaluation Axis | AlphaProof + Lean 4 (with TTRL) | Standalone Lean 4 + `aesop` / `omega` | Runtime CPU Precondition & Audit Baseline |
| :--- | :--- | :--- | :--- |
| **Kautz Taxonomy Type (1–6)** | **Type 2 / Type 6 (`Symbolic[Neuro]` + TTRL)** — AlphaZero MCTS + test-time RL verified step-by-step by Lean 4's kernel | **Pure Symbolic** — dependent type-theory kernel + deterministic decision procedures (`omega`, `linarith`, `simp`) | **Type 3 / Type 6 (`Neuro ⇄ Symbolic`)** — neural entity/intent extraction + sub-second constraint & SQL verification |
| **Time / Compute Complexity** | $O(N_{\text{TTRL}} \cdot I_{\text{MCTS}} \cdot C_{\text{Lean}})$ across millions of test-time lemma rollouts and Lean tactic elaborations | Decidable fragments (`omega` Presburger arithmetic) run in worst-case exponential / typical millisecond time; general CIC proof search is undecidable | $O(1)$ span extraction + linear $O(\|R\|)$ rule evaluation + indexed SQL validation |
| **Retraining / Weight-Update Cost** | `~80,000 TPU-days` offline RL pretraining + **50–500 TPU-days per hard theorem** during Test-Time RL | Zero ML training cost; requires expert human formalization into dependent types and Mathlib lemmas | **Zero-retrain**; rules, schemas, and relational constraints update declaratively without weight updates |
| **CPU / GPU Hardware Footprint** | Distributed cloud TPU pods + massive parallel CPU farms running headless Lean 4 `repl` servers | Standard laptop/server CPU (`2–16 GB` RAM compiling `Mathlib4` `.olean` caches) | Commodity CPU (`15–250 W`) pairing [`22.0 ms/doc` INT8 ONNX](https://huggingface.co/ypipe/gliner-neuro-symbolic-extractor) with `800M–32B` local models |
| **Typical Inference Latency** | **Minutes to 72 hours** per hard proof under TTRL | Milliseconds to seconds per tactic check once manually formalized | **tens of milliseconds to `< 1 s`** per interactive transaction (`YPipe Manifold Engine`, [`BFCL V4`](https://gorilla.cs.berkeley.edu/leaderboard.html)) |
| **Production Fit & Trade-offs** | Unmatched for open-ended mathematical conjecture proving and high-assurance compiler/cryptography kernel verification; 5–7 orders of magnitude too slow/costly for interactive transactional queries | Gold standard for formally verified software/protocol specifications (`Cedar`, cryptographic primitives) authored by proof engineers | Optimal for real-time operational workflows (SQL reconciliation, clinical posology, API preconditions) where dependent-type formalization is impractical |

---

## Engineering Trade-Offs & Limitations

* **The Auto-Formalization Soundness Gap:** While Lean 4's kernel guarantees with mathematical certainty that *a proof matches its formal theorem statement*, mistranslating an informal specification into the wrong Lean theorem statement (e.g., weakening a hypothesis to `False`) yields a vacuously valid proof—making specification fidelity the critical audit boundary.
* **The Compute-Latency Chasm:** Test-Time RL intentionally trades massive compute (`50–500` TPU-days over up to three days) for mathematical depth, placing it in an offline discovery tier rather than an interactive runtime SLA tier.

## Primary References

* Thomas Hubert et al., *"Olympiad-level formal mathematical reasoning with reinforcement learning"*, *Nature* (November 2025)
* Google DeepMind AlphaProof & AlphaGeometry 2 Report, *"AI achieves silver-medal standard solving International Mathematical Olympiad problems"*, July 2024: https://deepmind.google/discover/blog/ai-solves-imo-problems-at-silver-medal-level/
* Leonardo de Moura, Sebastian Ullrich, *"The Lean 4 Theorem Prover and Programming Language"*, CADE-28, Springer LNCS 12699, 2021: https://lean-lang.org/papers/lean4.pdf
* Lean 4 Compiler & Kernel Repository (`Apache-2.0`): https://github.com/leanprover/lean4
* Lean Prover Community — `mathlib4` Mathematical Library (`Apache-2.0`): https://github.com/leanprover-community/mathlib4
