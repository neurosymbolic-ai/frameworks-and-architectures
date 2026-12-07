# OpenSSA (`aitomatic/openssa`): Small Specialist Agents, `DANA` Domain Knowledge & Hierarchical Task Planner (`HTPlanner`)

[← `Frameworks & Architectures` Master List](../README.md) · [📊 26-Framework Matrix CSV](../data/frameworks-and-architectures-matrix.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [🧭 `Ontologies`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)

**[OpenSSA](https://github.com/aitomatic/openssa)** (`Apache-2.0`, Aitomatic) is an open-source **general LLM agentic orchestration SDK** purpose-built for **Small Specialist Agents (`SSAs`)** in industrial settings such as semiconductor fabs, energy grids, and manufacturing diagnostics. Rather than being a formal symbolic rule engine or native neuro-symbolic solver, `OpenSSA` orchestrates `DANA`, `HTPlanner`, and **Observe–Orient–Decide–Act (`OODA`)** LLM prompt loops over plain-text `set[Knowledge]` domain strings and user-supplied `BaseResource` tools—upgrading to **Kautz Type 3 (`LLM-Modulo`)** when coupled externally with deterministic calculators or validators.

---

## 1. Architectural Mechanics

1. **Plain-Text Domain Knowledge Injection (`DANA` / `set[Knowledge]`):** `DANA.knowledge` stores `set[Knowledge]`—plain-text strings (SOPs, expert heuristics, and equipment notes) injected directly into LLM prompts so domain engineers can read and edit guidance without retraining weights.
2. **Hierarchical Task Planner (`HTPlanner`) + `OODA` Execution:** Decomposes diagnostic queries into bounded sub-task trees via `HTPlanner` (`openssa.core.programming.hierarchical.planner`), executing **OODA** LLM reasoning loops that can invoke user-supplied `BaseResource` tools (such as external telemetry queries or deterministic numerical calculators).

---

## 2. Python Reference Pattern (`OpenSSA` `DANA` Agent)

```python
from openssa.core.agent.dana import DANA
from openssa.core.program_store.program_store import ProgramStore
from openssa.core.programming.hierarchical.planner import HTPlanner

pump_sop = (
    "Pump Cavitation SOP: If suction pressure < vapor pressure + 0.25 bar "
    "and RMS vibration > 4.5 mm/s, classify as CAVITATION_CRITICAL and "
    "throttle discharge valve while inspecting the mechanical seal."
)
agent = DANA(knowledge={pump_sop}, program_store=ProgramStore())
answer = agent.solve("Suction pressure is 0.9 bar (vapor=0.8 bar) and vibration is 6.1 mm/s. Diagnose action.")
```

---

## 3. Complexity & Production Trade-Offs

| Axis | Technical Assessment |
| :--- | :--- |
| **Kautz Taxonomy Role** | **General LLM Agentic Orchestration SDK $\rightarrow$ `Type 3` (`LLM-Modulo`)** when coupled with external deterministic `BaseResource` calculators or validators |
| **Where It Excels** | Industrial maintenance, semiconductor fab yield triage, and HVAC/grid fault isolation using domain-expert SOP text and custom tool integrations |
| **Trade-Offs** | Contains no built-in rule parser/compiler (`RULE ... IF ... THEN` DSL) or formal `SMT` / `SHACL` proof engine; `Knowledge` items are plain-text strings interpreted within LLM `OODA` prompt loops |
| **Repository & License** | [`aitomatic/openssa`](https://github.com/aitomatic/openssa) · `Apache-2.0` (`Python >=3.12, <3.14`) |
