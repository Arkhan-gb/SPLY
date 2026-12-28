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

The long-term directions remain research goals, not implemented capabilities.

## Accepted first experimental target

ADR-0001 has been accepted by the project owner.

The first experimental target is exact recovery of **univariate polynomials over Q** from finite, exact, noise-free rational observations, with an explicitly declared maximum degree bound. This is a narrow calibration problem, not general function discovery.

The initial scope excludes noisy data, irrational/transcendental functions, multivariate polynomials, and unrestricted symbolic expressions. Exact observations do not automatically establish a unique generating function outside the declared polynomial class and degree bound.

No implementation is authorized yet. The input contract, insufficient/inconsistent-data behavior, sampling and evaluation protocol, baselines, metrics, resource budgets, and acceptance criteria remain to be specified and reviewed.

## Essential distinctions

- Numerical fit ≠ generalization.
- Held-out performance ≠ proof over a domain.
- Symbolic equivalence ≠ empirical adequacy of a scientific model.
- Correlation ≠ causation.
- No candidate found ≠ no candidate exists.
- A tool's inability to prove equality or inequality ≠ disproof.

Potential claim states: `VERIFIED`, `UNVERIFIED`, `REJECTED`, `UNKNOWN`. Define the claim and required evidence before using them in software.

## Architecture direction (proposed)

A shared core may coordinate input/representation, pattern analysis, hypothesis generation, search, independent verification, experiment tracking, and knowledge management. Specialized engines own domain semantics and validation. Interfaces, UI/CLI, and persistence remain separate from mathematical reasoning.

Learning/history may recommend strategies but must never decide mathematical truth. This architecture remains a proposal and should be simplified if experiments show a smaller design is sufficient.

## Current repository status

- Repository: `Arkhan-gb/SPLY`.
- Stage: Phase Zero — definition, mathematical foundations, architecture, research planning.
- No executable engine, API, CLI, dataset pipeline, or verified scientific capability is claimed.
- Legacy experimental files `alpha.py` and `beta.py` are explicitly excluded; do not recover, reuse, repair, or base the new design on them.

## Decision discipline

The Charter and accepted ADRs define approved decisions. Other algorithms, frameworks, libraries, storage, and formal verification choices remain proposals until an ADR or specification is reviewed and accepted. Do not convert chat suggestions into project decisions without recording and reviewing them.

## Immediate priorities

1. Write the v0 mathematical specification for exact univariate polynomial recovery over Q.
2. Define input representation, degree-bound semantics, and insufficient/inconsistent-data outcomes.
3. Design an evaluation protocol with explicit sampling strategies that can expose misleading train/test splits.
4. Select fair exact-arithmetic baselines and operational metrics.
5. Set measurable Phase Zero exit criteria; only then approve the first implementation milestone.
