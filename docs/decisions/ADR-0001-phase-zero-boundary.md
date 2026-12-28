# ADR-0001: Keep the project in Phase Zero until the first research problem is specified

- **Status:** Accepted.
- **Date:** 2026-12-28.
- **Decision owner:** Project owner.
- **Related:** Project Charter, Mathematical Foundations, System Architecture, Research Roadmap.

## Context

SPLY has a broad long-term ambition across function discovery, integrals, theorem discovery, scientific models, and structural mathematics. Implementation before defining the first mathematical problem, evidence standard, and evaluation protocol risks speculative architecture and unverifiable claims.

## Decision

Keep the repository in Phase Zero until the first research specification and evaluation protocol are complete and reviewed.

The first experimental target is **exact recovery of univariate polynomials over the rational numbers (Q) from finite, exact, noise-free observations**.

For this initial target:
- Inputs are finite pairs `(x_i, y_i)` with rational values represented exactly.
- The target is a univariate polynomial with rational coefficients.
- A maximum degree bound `d` is part of the declared problem.
- The initial experiment will investigate when the observations determine a unique polynomial of degree at most `d`, when they are inconsistent with that class, and when the available information is insufficient under the declared input policy.
- No noisy observations, irrational/transcendental functions, multivariate polynomials, or unrestricted symbolic expressions are included in this first target.

This is a bounded calibration experiment for mathematical representation, exact computation, and verification. It is **not** a claim that SPLY can discover arbitrary functions, and it does not replace the broader long-term research vision.

No production implementation is authorized by this decision alone. The input contract, behavior for insufficient or inconsistent observations, evaluation sampling, baselines, metrics, resource budgets, and acceptance criteria must still be specified and reviewed.

Treat shared-core plus specialized-engine architecture as a design hypothesis, not an immutable implementation requirement. Avoid speculative abstractions until experiments justify them.

## Consequences

Benefits:
- Gives the first research effort a precise mathematical class.
- Makes exact verification and reproducible synthetic tests feasible.
- Creates a controlled baseline before expanding to harder function families.

Costs and risks:
- The first experiment is intentionally narrow and does not address noisy or real-world scientific data.
- Exact polynomial recovery is a calibration milestone, not evidence of general discovery capability.
- Phase Zero can still become endless unless remaining specification work has measurable exit criteria.

## Revisit when

Revisit the scope after the first specification and evaluation protocol have been reviewed, or when evidence from experiments justifies expanding the hypothesis class. Any expansion must state its mathematical and evaluation consequences.
