# ADR-0001: Keep the project in Phase Zero until the first research problem is specified

- **Status:** Proposed — owner review required.
- **Date:** 2026-12-28.
- **Decision owner:** Project owner.
- **Related:** Project Charter, Mathematical Foundations, System Architecture, Research Roadmap.

## Context
SPLY has a broad long-term ambition across function discovery, integrals, theorem discovery, scientific models, and structural mathematics. Implementation before defining the first mathematical problem, evidence standard, and evaluation protocol risks speculative architecture and unverifiable claims.

## Proposed decision
Keep the repository in Phase Zero. Treat Function Discovery as the proposed first research track. Do not create production code or empty engine packages until problem class, candidate space, evaluation protocol, and acceptance criteria are reviewed.

Treat shared-core plus specialized-engine architecture as a design hypothesis, not immutable implementation requirement.

## Consequences
Benefits: reduces premature complexity, makes claims testable, creates shared context, and keeps future directions visible without implying implementation.

Costs/risks: documentation delays prototype; architecture may change after experiments; Phase Zero may become endless without enforced exit criteria.

## Revisit when
The Function Discovery specification meets the Phase Zero exit criteria in the Research Roadmap.
