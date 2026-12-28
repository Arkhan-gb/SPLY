# Research Roadmap — Phase Zero and First Milestones

**Status:** Proposed sequence; milestones are gates, not delivery-date promises.

## Phase Zero — Foundations (current)
**Objective:** establish a precise, reviewable research problem and engineering boundary.

Work: review Charter and foundations; define terms/evidence levels/limitations; select bounded first problem class and grammar; define datasets, baselines, evaluation splits, metrics, budgets; compare technology only when justified.

Exit criteria:
- Reviewed Function Discovery specification.
- Explicit acceptance criteria and failure conditions.
- Reproducible evaluation protocol on paper.
- No unresolved ambiguity blocks a minimal prototype.

## Phase One — Experimental prototypes (not approved yet)
Compare simple approaches on controlled problems: finite differences/sequence analysis, polynomial baselines, restricted symbolic search, complexity-aware ranking, held-out testing, ambiguous/adversarial examples.

Exit criteria: tested baselines; reproducible data/evaluation; failures/runtime/memory reported; no broad capability claims from narrow benchmarks.

## Phase Two — Minimal Function Discovery prototype (future)
Potential capabilities: typed input; controlled grammar; bounded search; transparent ranking; independent evaluation; experiment records.

Exit criteria: agreed tests pass; independent benchmark results published; supported domain and limitations documented.

## Phase Three — Robustness and expansion (future)
Investigate noise, larger search spaces, additional constraints, active observation selection, and broader function families. Expansion must be evidence-driven.

## Later tracks
Integral, Theorem/Conjecture, Scientific Model, and Structural Discovery each require separate problem definitions, mathematical foundations, evidence standards, benchmarks, and verification. Do not add them for appearance.

## Governance
Advance only when exit criteria are met and reviewed. Record failed experiments. Roadmap changes require rationale and material architectural changes require an ADR.
