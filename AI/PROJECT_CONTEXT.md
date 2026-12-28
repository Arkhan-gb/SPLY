# SPLY — Canonical Project Context

**Role:** persistent compact context for all contributors. **Stage:** Phase Zero. **Baseline date:** 2026-12-28.

## Identity and mission
SPLY (Mathematical & Scientific Discovery System) is a proposed computational research system for investigating mathematical structures and scientific models from observations, data, constraints, sequences, and relationships. The ambition goes beyond curve fitting: formulate testable hypotheses, search structured candidate spaces, and evaluate findings with independent verification and explicit uncertainty.

Mission: develop reliable computational methods that turn mathematical and scientific information into testable hypotheses and systematically evaluate possible explanations.

## Non-negotiable principles
1. Mathematical correctness over apparent sophistication.
2. Evidence and verification over plausible output.
3. Reproducibility and traceability.
4. Explicit assumptions, domains, uncertainty, and limitations.
5. Independent verification separated from discovery.
6. Measured computational efficiency and resource budgets.
7. Incremental engineering justified by experiments.

## Long-term research directions (not implemented)
- Function Discovery.
- Integral Discovery.
- Theorem/conjecture discovery.
- Scientific Model Discovery.
- Structural discovery, including geometric, algebraic, and combinatorial structures.

**Function Discovery is the proposed first track.** Do not implement all tracks simultaneously.

## Initial research problem (proposed)
Investigate whether expressions can be inferred from finite numerical observations plus explicit constraints. Early experiments may include point sets, simple sequences, polynomial relationships, selected elementary functions, candidate generation/ranking, held-out evaluation, symbolic/numerical checks, and resource measurement.

Finite observations generally underdetermine a function: many functions can agree on the same finite points. Report conditional hypotheses, not unique truths, unless stronger assumptions or proof justify uniqueness.

## Essential distinctions
- Numerical fit ≠ generalization.
- Held-out performance ≠ proof over a domain.
- Symbolic equivalence ≠ empirical adequacy of a scientific model.
- Correlation ≠ causation.
- No candidate found ≠ no candidate exists.
- A tool's inability to prove equality or inequality ≠ disproof.

Potential claim states: `VERIFIED`, `UNVERIFIED`, `REJECTED`, `UNKNOWN`. Define the claim and required evidence before using them in software.

## Architecture direction (proposed)
A shared core may coordinate input/representation, pattern analysis, hypothesis generation, search, independent verification, experiment tracking, and knowledge management. Specialized engines own domain-specific semantics and validation. Interfaces, UI/CLI, and persistence remain separate from mathematical reasoning.

Learning/history may recommend strategies but must never decide mathematical truth.

## Current repository status
- Repository: `Arkhan-gb/SPLY`.
- Stage: Phase Zero — definition, mathematical foundations, architecture, research planning.
- No executable engine, API, CLI, dataset pipeline, or verified scientific capability is claimed.
- Legacy experimental files `alpha.py` and `beta.py` are explicitly excluded; do not recover, reuse, repair, or base the new design on them.

## Decision discipline
The Charter and this context define intent and constraints. Algorithms, frameworks, libraries, storage, and formal verification remain proposals until an ADR is reviewed and accepted. Do not convert chat suggestions into project decisions without recording and reviewing them.

## Immediate priorities
1. Review and stabilize Phase Zero documents.
2. Define the mathematical problem class and evaluation protocol for Function Discovery.
3. Compare candidate search strategies and baselines in a research plan.
4. Specify interfaces and acceptance criteria.
5. Only then approve the first implementation milestone.
