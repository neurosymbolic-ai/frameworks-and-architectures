# OpenSSA (`aitomatic/openssa`): Small Specialist Agents, `DANA` Domain Knowledge & Hierarchical Task Plans (`HTP`)

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[OpenSSA](https://github.com/aitomatic/openssa)** (`Apache-2.0`, Aitomatic) is an open-source **industrial Neuro-Symbolic agentic framework (`Kautz Type 3 / Type 6`)** purpose-built for **Small Specialist Agents (`SSAs`)** in semiconductor fabs, energy grids, and manufacturing diagnostics—where physical laws, equipment tolerances, and standard operating procedures (`SOPs`) must override generic LLM priors.

---

## 1. Architectural Mechanics

1. **Explicit Domain Knowledge Injection (`DANA` / Expert Heuristics):** Separates vetted industrial domain facts, formulas, and equipment failure trees from the language model's statistical weights so domain engineers audit and update rules directly in structured text/YAML.
2. **Hierarchical Task Plans (`HTP`) + `OODA` Execution:** Decomposes complex diagnostic queries into explicit, bounded sub-task trees (`HTP`), executing **Observe–Orient–Decide–Act (`OODA`)** reasoning loops grounded against live sensor telemetry and deterministic physics/numerical calculators.

---

## 2. Python Reference Pattern (`OpenSSA` `DANA` Agent)

```python
from openssa import DANA, ProgramStore, HTP

kb = \"\"\"
RULE PUMP_CAVITATION_INVARIANT:
  IF suction_pressure_bar < vapor_pressure_bar + 0.25 AND vibration_rms_mm_s > 4.5
  THEN status = CAVITATION_CRITICAL AND required_action = THROTTLE_VALVE_AND_INSPECT_SEAL
\"\"\"
agent = DANA(knowledge={"pump_sop": kb}, program_store=ProgramStore())
answer = agent.solve("Suction pressure is 0.9 bar (vapor=0.8 bar) and vibration is 6.1 mm/s. Diagnose action.")
```

---

## 3. Complexity & Production Trade-Offs

| Axis | Technical Assessment |
| :--- | :--- |
| **Kautz Taxonomy Role** | **Type 3 / Type 6** — structured domain knowledge + hierarchical task decomposition guiding specialist SLMs/LLMs |
| **Where It Excels** | Industrial maintenance, semiconductor fab yield triage, and HVAC/grid fault isolation using domain-expert heuristics |
| **Trade-Offs** | Rules in `OpenSSA` are primarily structured natural-language/heuristic programs interpreted in the `OODA` loop rather than compiled into formal `SMT` / `SHACL` mathematical proofs |
| **Repository & License** | [`aitomatic/openssa`](https://github.com/aitomatic/openssa) · `Apache-2.0` (`Python 3.10+`) |
