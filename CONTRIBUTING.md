# Contributing & Submitting Corrections to `neurosymbolic-ai/frameworks-and-architectures`

> **🤖 Deep AI Research Notice — Maintainer & Community Corrections Welcome!**
> This repository and its framework dossiers were synthesized with **Deep AI Research** alongside primary documentation and academic paper checks. If you spot any inaccuracy in an API snippet, license identifier, benchmark figure, or native-vs-hybrid classification—or if you maintain one of the featured projects and would like your description updated—**please open a Pull Request or Issue!** Corrections are prioritized.

## How to Submit a Correction or Add a Framework

1. **Be Explicit About Native vs. Hybrid Role:** Clearly distinguish whether a project is:
   - a **native neuro-symbolic framework** (couples neural representations/LLMs and formal symbolic reasoning out-of-the-box),
   - a **pure symbolic engine** (deterministic solver, rule engine, or ontology store used as a verifier/planner alongside external LLMs/encoders), or
   - a **general LLM orchestration SDK** (provides interceptor/guardrail/refinement hooks into which external symbolic verifiers can be wired).
2. **Update the Dossier & Matrix:** Add or edit the dedicated Markdown file in `jvm-and-enterprise-java/`, `differentiable-and-probabilistic/`, `agentic-and-orchestration/`, `solver-guided-discovery/`, or `formal-laws/`, and keep [`data/frameworks-and-architectures-matrix.csv`](data/frameworks-and-architectures-matrix.csv) and [`README.md`](README.md) synchronized with exact SPDX license identifiers and primary paper/repository URLs.
