# AiZynthFinder: Neural-Guided Monte Carlo Tree Search for Retrosynthetic Planning

[← `Frameworks & Architectures` Master List](../README.md) · [📊 Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

Computer-aided synthesis planning (CASP) requires decomposing a target organic molecule backward into commercially purchasable precursors across an exponentially branching reaction space. Pure sequence-to-sequence SMILES generators frequently emit chemically invalid disconnections, whereas unguided symbolic rule expansion explodes combinatorially. **[AiZynthFinder](https://github.com/MolecularAI/aizynthfinder)** (MIT License, AstraZeneca Molecular AI; [Genheden et al., 2020](https://jcheminf.biomedcentral.com/articles/10.1186/s13321-020-00472-1); [Saigiridharan et al., 2024](https://jcheminf.biomedcentral.com/articles/10.1186/s13321-024-00860-x)) is a genuinely neuro-symbolic framework out-of-the-box (`Kautz Type 2: Symbolic[Neuro]`) that solves multi-step retrosynthesis in industrial production by embedding ONNX neural policy and filter networks inside symbolic **Monte Carlo Tree Search (MCTS)** and **Retro\*** search backed by **[RDKit](https://github.com/rdkit/rdkit)** (BSD-3-Clause) SMARTS chemistry.

---

## Architectural Mechanics

`AiZynthFinder 4.0` implements Henry Kautz's **Type 2 (`Symbolic[Neuro]`)** architecture—where a formal search algorithm owns state transitions, chemical validity, and termination proofs while invoking neural networks strictly as heuristic priors and pruning filters:

1. **Neural Expansion Policies (`ModelZoo`):** Given an ECFP4 molecular fingerprint or SMILES string, an ONNX policy network ranks the top-$k$ candidate reaction templates (extracted from USPTO or proprietary electronic lab notebooks) by predicted prior probability. Version 4.0 extends expansion to template-free transformers (`Chemformer`) and specialized ring-disconnection models (`RingBreaker`).
2. **Symbolic RDKit Graph Application:** Top-ranked SMARTS reaction templates execute deterministically against the molecular graph via `RDKit`, guaranteeing valence conservation, atom mapping, and valid reactant structures.
3. **Neural Quick-Filter Pruning:** Before adding generated precursors to the search tree, a fast binary feasibility classifier screens out thermodynamically or synthetically implausible disconnections.
4. **MCTS / Retro\* & InChIKey Stock Termination:** Upper Confidence Bound (UCT) MCTS or AND/OR tree search (`Retro*`) balances exploration and exploitation until every leaf molecule matches an exact `InChIKey` hash inside a verified building-block stock database (`ZINC`, `eMolecules`, or internal inventory HDF5).

![AiZynthFinder vertical MCTS retrosynthesis tree search compared with horizontal neuro-symbolic workflow governance](../images/aizynthfinder-mcts-retrosynthesis.png)

---

## Reference Implementation Pattern

```python
from aizynthfinder.aizynthfinder import AiZynthFinder

# 1. Load user-supplied declarative YAML configuration (local ONNX policies, quick-filter, ZINC stock HDF5)
finder = AiZynthFinder(configfile="config.yml")
finder.stock.select("zinc")
finder.expansion_policy.select("uspto")
finder.filter_policy.select("uspto")

# 2. Configure symbolic search bounds
finder.config.search.algorithm = "mcts"       # or "retrostar" AND/OR search
finder.config.search.max_transforms = 6       # max retrosynthetic depth
finder.config.search.iteration_limit = 200
finder.config.search.time_limit = 120         # seconds

# 3. Execute neural-guided symbolic MCTS from target SMILES (Atorvastatin)
finder.target_smiles = "CC(C)c1c(C(=O)Nc2ccccc2)c(-c2ccccc2)c(-c2ccc(F)cc2)n1CC[C@@H](O)C[C@@H](O)CC(=O)O"
finder.tree_search()
finder.build_routes()

stats = finder.extract_statistics()
print(f"Solved in stock: {stats['is_solved']} | Top score: {stats['top_score']:.3f} | Trees: {stats['number_of_nodes']}")
```

---

## Multi-Axis Architecture Scorecard

| Evaluation Axis | AiZynthFinder 4.0 (MCTS + ONNX + RDKit) | Pure Seq2Seq SMILES LLM Baseline | General Neuro-Symbolic Tool Runtime Baseline |
| :--- | :--- | :--- | :--- |
| **Kautz Taxonomy Type (1–6)** | **Type 2 (`Symbolic[Neuro]`)** — MCTS / `Retro*` search & RDKit SMARTS calling ONNX heuristics | **Type 1 (`Neural`)** — autoregressive token prediction over linearized SMILES strings | **Type 3 / Type 6 (`Neuro ⇄ Symbolic`)** — schema-governed tool orchestration + ontology/SQL checks |
| **Time / Compute Complexity** | $O(I \cdot k \cdot C_{\text{SMARTS}})$ for $I$ MCTS iterations ($100\text{–}500$), top-$k$ templates ($k \approx 50$), plus $O(1)$ `InChIKey` hash lookup | $O(B \cdot d \cdot L^2)$ unverified beam search; exponential validity decay over depth $d$ | $O(1)$ precondition check + external solver invocation (`Couplings` / subprocess) |
| **Retraining / Weight-Update Cost** | **Zero-retrain** for stock catalog updates (`InChIKey` HDF5 swap); ONNX policy retrained only for novel reaction classes | Requires full SFT/RLHF retraining when reaction distributions or stock constraints shift | **Zero-retrain**; invokes domain solvers as typed tools and updates compliance rules declaratively |
| **CPU / GPU Hardware Footprint** | **CPU-native** (`2–8` cores, `4–8 GB` RAM) using ONNX Runtime for template policies; GPU optional for `Chemformer` | `16–80 GB` GPU VRAM for competitive multi-step chemical language models | Standard CPU (`15–250 W`) orchestrating compact `800M–32B` models + domain CLI/MCP solvers |
| **Typical Inference Latency** | `5–120 s` per target molecule (`100–500` MCTS rollouts to verified stock termination) | `1–10 s` on GPU, but without guaranteed valence validity or stock termination proof | Millisecond precondition checks (`YPipe Manifold Engine`, [`BFCL V4`](https://gorilla.cs.berkeley.edu/leaderboard.html)) wrapping asynchronous solver runs |
| **Production Fit & Trade-offs** | Gold standard for industrial retrosynthesis and purchasable route planning; strictly domain-vertical to molecular graph chemistry | Useful only as a template-free single-step proposer inside a symbolic search wrapper | Optimal for horizontal R&D workflows—chaining compound intake, LIMS SQL queries, WHO ATC safety rules, and `aizynthcli` execution |

---

## Engineering Trade-Offs & Limitations

* **Template Coverage vs. Novel Chemistry:** SMARTS template policies guarantee syntactic chemical validity via `RDKit`, but cannot invent reaction mechanisms absent from their template library unless hybridized with template-free `Chemformer` policies—which increases per-node expansion latency.
* **Domain Specificity:** `AiZynthFinder` is an exemplary vertical scientific solver rather than a general reasoning engine; in pharmaceutical IT stacks, it operates cleanly as a deterministic callable microservice alongside relational LIMS databases and clinical ontology engines.

## Primary References

* Samuel Genheden, Amol Thakkar, Veronika Chadimová, Jean-Louis Reymond, Ola Engkvist, Esben Bjerrum, *"AiZynthFinder: a fast, robust and flexible open-source software for retrosynthetic planning"*, *Journal of Cheminformatics* 12, 70 (2020): https://jcheminf.biomedcentral.com/articles/10.1186/s13321-020-00472-1
* Lakshidaa Saigiridharan, Alan Kai Hassen, Helen Lai, Paula Torren-Peraire, Ola Engkvist, Samuel Genheden, *"AiZynthFinder 4.0: developments based on learnings from 3 years of industrial application"*, *Journal of Cheminformatics* 16, 57 (2024): https://jcheminf.biomedcentral.com/articles/10.1186/s13321-024-00860-x
* AstraZeneca MolecularAI — AiZynthFinder Repository (MIT): https://github.com/MolecularAI/aizynthfinder
* RDKit Open-Source Cheminformatics (BSD-3-Clause): https://github.com/rdkit/rdkit
