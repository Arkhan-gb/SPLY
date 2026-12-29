# Research Roadmap — Phase Zero and First Milestones

**Status:** Proposed sequence; milestones are gates, not delivery-date promises.  
**Current stage:** Phase Zero — independent review and closure of the polynomial recovery specification.

## Phase Zero — Foundations and specification (current)
**Objective:** establish a precise, reviewable research problem and engineering boundary before implementation.

### Completed
- Project charter, mathematical foundations, architecture proposal, AI collaboration rules, and ADR-0001 recorded.
- Initial independent Phase Zero review (findings F1–F11) incorporated.
- Owner approved exact recovery of univariate polynomials over Q from finite, exact, noise-free rational observations with an explicit maximum degree bound.
- Draft `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md` created and merged as PR #4. It remains a draft, not accepted.

### Current work
Follow `AI/NEXT_ACTIONS.md` as the operational task list:
1. Independent mathematical review of the specification.
2. Independent engineering/security review.
3. Consolidate findings and resolve blockers.
4. Freeze rational input/output contracts, statuses, baselines, test ranges, resource limits, and reproducible evaluation protocol.
5. Obtain explicit owner acceptance.

### Phase Zero exit criteria
- Reviewed specification and evaluation protocol.
- Input, normalization, status, and output contracts have no unresolved blocking ambiguity.
- Explicit acceptance criteria and failure conditions.
- Reproducible evaluation protocol, generator, case families, baselines, and measurement environment.
- Independent verifier responsibilities and separation documented.
- No unresolved ambiguity blocks a minimal prototype.
- Human owner explicitly authorizes the implementation milestone.

**Implementation gate: CLOSED until all criteria are reviewed and accepted.**

## Phase One — Experimental prototypes (not approved yet)
Only after a separate implementation plan is approved: implement the narrow exact polynomial recovery calibration experiment; compare exact reference methods; build independent verification and deterministic tests; report failures, runtime, memory, and limits.

Exit criteria: agreed tests pass; exact recovery/classification criteria met on frozen in-scope suite; independent verifier checks candidates; reproducible benchmark report published; limitations documented.

## Phase Two — Minimal Function Discovery prototype (future)
Potential capabilities: typed input, controlled grammar, bounded search, transparent ranking, independent evaluation, experiment records. Requires a separate scope and approval.

## Phase Three — Robustness and expansion (future)
Investigate noise, larger search spaces, additional constraints, active observation selection, and broader function families. Expansion must be evidence-driven.

## Later tracks
Integral, Theorem/Conjecture, Scientific Model, and Structural Discovery each require separate problem definitions, mathematical foundations, evidence standards, benchmarks, and verification. Do not add them for appearance.

## Governance
Advance only when exit criteria are met and reviewed. Record failed experiments. Material scope or architecture changes require owner approval and an ADR. Every contributor must leave a dated handoff; see `AI/WORK_PROTOCOL.md`.
