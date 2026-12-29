# SPLY — Canonical Project Context

**Role:** persistent compact context for all contributors.  
**Stage:** Phase Zero — specification review.  
**Last updated:** 2026-12-28.

## Identity and mission
SPLY (Mathematical & Scientific Discovery System) is a proposed computational research system for investigating mathematical structures and scientific models from observations, data, constraints, sequences, and relationships. Its long-term ambition is to formulate testable hypotheses, search structured candidate spaces, and evaluate findings with independent verification and explicit uncertainty.

## Non-negotiable principles
1. Mathematical correctness over apparent sophistication.
2. Evidence and verification over plausible output.
3. Reproducibility and traceability.
4. Explicit assumptions, domains, uncertainty, and limitations.
5. Independent verification separated from discovery.
6. Measured computational efficiency and resource budgets.
7. Incremental engineering justified by experiments.

## Core product direction — pattern and relationship discovery (owner-requested direction; not implemented)
The central long-term capability is to detect patterns within information, connect relationships across datasets or sources, and assemble those relationships into candidate explanations. Outputs may include equations, symbolic rules, graphs, mathematical structures, or scientific models. The engine should preserve provenance, compare competing explanations, expose missing evidence, and route claims to independent verification. It must not assume that a pattern implies causation or that finite observations identify a unique law.

## Long-term research directions (not implemented)
Function discovery; integral discovery; theorem/conjecture discovery; scientific model discovery; geometric, algebraic, and combinatorial structural discovery. These are research goals, not implemented capabilities.

## Accepted first experimental target
ADR-0001 is accepted. The first experiment is exact recovery of **univariate polynomials over Q** from finite, exact, noise-free rational observations, with an explicitly declared maximum degree bound. This is a narrow calibration problem, not general function discovery.

Initial exclusions: noisy data, irrational/transcendental functions, multivariate polynomials, and unrestricted symbolic expressions. Exact observations do not establish a unique generating function outside the declared class and degree bound.

## Current verified status
- PRs #1–#7 are merged.
- Specification version 0.2 is a draft; it is not accepted.
- `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md` exists and remains a draft for independent review, not accepted.
- Implementation is not authorized.
- No recovery engine, independent verifier, benchmark generator, automated test suite, CLI, API, or database is claimed to exist.
- The independent Phase Zero review is in `docs/reviews/2026-12-28-phase-zero-review.md`; findings F1–F11 should be checked directly.
- The current exact next steps and task order are in `AI/NEXT_ACTIONS.md`. That file is the operational handoff; verify it against live GitHub before acting.

## Essential distinctions
- Numerical fit ≠ generalization.
- Held-out performance ≠ proof over a domain.
- Symbolic equivalence ≠ empirical adequacy of a scientific model.
- Correlation ≠ causation.
- No candidate found ≠ no candidate exists.
- A tool's inability to prove equality or inequality ≠ disproof.

Potential claim states such as VERIFIED, UNVERIFIED, REJECTED, and UNKNOWN must be defined against explicit claims and evidence before software use.

## Architecture direction (proposed)
A shared core may coordinate input/representation, pattern analysis, hypothesis generation, search, independent verification, experiment tracking, and knowledge management. Specialized engines own domain semantics and validation. Keep UI/CLI and persistence separate from mathematical reasoning. This is a design hypothesis, not an implementation mandate. Learning/history may suggest strategies but must never decide mathematical truth.

## Decision discipline
The Charter and accepted ADRs define approved decisions. Other algorithms, frameworks, libraries, storage, and formal verification choices remain proposals until reviewed and accepted. Do not convert chat suggestions into project decisions without recording them.

## Owner and collaboration
The human project owner sets priorities and retains final acceptance authority. Every contributor must inspect the live repository, use focused branches/PRs, document evidence and actual tests, and leave a dated handoff for the next contributor. See `AI/START_HERE.md`, `AI/NEXT_ACTIONS.md`, and `AI/WORK_PROTOCOL.md`.
