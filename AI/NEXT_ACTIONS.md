# SPLY — Current Mission and Next Actions

**Last updated:** 2026-12-29  
**Status:** Active handoff; Phase Zero.  
**Owner:** Human project owner (final authority).  
**Current task:** Obtain an independent adversarial review of specification v0.2 using `docs/reviews/INDEPENDENT_REVIEW_REQUEST_V0_2.md`.  
**Implementation gate:** CLOSED. Do not start implementation until the specification, evaluation protocol, and acceptance criteria are reviewed and explicitly accepted by the owner.

This file is the operational starting point for the next human or AI contributor. Always verify the live repository before acting; this document is a handoff snapshot and may become stale.

## 1. Read first

1. `AI/START_HERE.md`
2. `AGENTS.md`
3. `AI/PROJECT_CONTEXT.md`
4. This file: `AI/NEXT_ACTIONS.md`
5. `AI/WORK_PROTOCOL.md`
6. `AI/AGENT_REGISTRY.md` and the latest entries in `AI/SHARED_WORKSPACE.md`
7. `docs/decisions/ADR-0001-phase-zero-boundary.md`
8. `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md`
9. `docs/reviews/2026-12-28-phase-zero-review.md` and `docs/RESEARCH_ROADMAP.md`

Then inspect current main, branches, open/closed PRs, issues, and recent commits. Do not trust this handoff over newer repository evidence.

## 2. Verified project state at this handoff

- PRs #1–#7 are merged into the repository history.
- Specification version 0.2 (draft) answers review findings F1–F5 and F8; it is not accepted. The next task is Task 1 and Task 2 below, on version 0.2, by a contributor other than its author.
- ADR-0001 is accepted: first experiment is exact recovery of univariate polynomials over Q from finite, exact, noise-free rational observations, with an explicit maximum degree bound.
- `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md` exists but is explicitly a draft for independent review, not accepted.
- No implementation is authorized yet.
- No polynomial recovery engine, independent verifier, benchmark generator, automated test suite, CLI, API, or database is claimed to exist.
- The prior Claude review produced findings F1–F11; consult the review file rather than relying on summaries.
- The specification proposes exact Lagrange/Newton reference methods, an independent verifier, deterministic synthetic evaluation, status classification, and proposed Phase Zero exit gates. These are proposals, not completed code or experiments.

## 3. Immediate next actions — do these in order

### Current owner action — assign independent review
Send `docs/reviews/INDEPENDENT_REVIEW_REQUEST_V0_2.md` (or its GitHub URL) to a different AI/model than the author of v0.2. Ask it to return a report with evidence and counterexamples. No repository write access is required for the reviewer. The owner should bring the report back for consolidation.



### Task 1 — Independent mathematical review
Review `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md` without editing it first. Check:
- uniqueness/insufficiency theorem, including degree zero;
- classification of repeated x, conflicting observations, exactly d+1 points, and more than d+1 points;
- rational syntax and canonicalization rules;
- zero-polynomial representation and output schema;
- whether every status has a precise mathematical or operational meaning.

Deliver a review with severity, exact section/line references, counterexamples where applicable, and a clear distinction between blockers and optional improvements.

### Task 2 — Independent engineering/security review
Check input parsing, resource limits, verifier independence, hidden-answer leakage in evaluation, reproducibility, and separation of components. Do not recommend broad architecture or dependencies without a concrete need.

### Task 3 — Resolve review findings
The coordinator consolidates findings into:
- blocking correctness issues;
- required clarifications;
- optional improvements;
- rejected suggestions with reasons.

The human owner decides material scope and policy changes. Record accepted decisions in the spec and, where appropriate, an ADR. Do not silently turn reviewer suggestions into project policy.

### Task 4 — Freeze the specification and evaluation protocol
Close the open decisions in section 14 of the spec: rational input canonicalization, duplicate policy, output schema/status names, baseline selection, initial degree/bit-length/dataset ranges, reference environment and measurement method, and engineering review requirements. Define reproducible test cases and resource-limit behavior.

### Task 5 — Owner acceptance gate
Ask the human owner to explicitly accept the revised specification and Phase Zero exit criteria. Until that happens, do not implement the engine.

### Task 6 — Separate implementation plan
Only after acceptance, prepare a bounded implementation plan with modules, interfaces, exact tests, baselines, verifier independence checks, resource budgets, risks, and measurable acceptance criteria. Submit it for owner approval before coding.

## 4. Work rules for every contributor

- Check GitHub before every SPLY task; inspect current files and PRs, not just chat history.
- Start with a bounded task and state its scope, dependencies, risks, and acceptance criteria.
- Use a dedicated branch and a focused PR for changes. Never merge your own PR unless the owner explicitly instructs you.
- Do not implement ahead of accepted specifications.
- Never claim a test, proof, benchmark, review, or experiment that was not actually performed. Include exact commands and outcomes.
- Separate facts, hypotheses, proposals, owner decisions, and implemented behavior.
- Update the relevant canonical documents whenever project state or decisions change.
- Append a dated handoff to `AI/SHARED_WORKSPACE.md` before finishing.
- Update `AI/PROJECT_CONTEXT.md`, this file, the roadmap, or the registry if their facts/status changed.
- Leave the next contributor one concrete next action, not a vague instruction such as “continue research.”
- Do not erase previous handoffs; append new entries and mark superseded information clearly.
- Never invent another agent's participation or assume agents can message each other.

## 5. Required completion/handoff report

Every task must leave a report containing:
- Agent/tool and model, only if known;
- date, role, task, and status;
- branch, PR, and files inspected/changed;
- findings with evidence and exact references;
- tests/experiments actually run, or explicitly “not run”;
- unresolved questions, risks, and decisions needed from owner;
- one requested next action for the next contributor.

## 6. Collaboration model and limits

GitHub is the shared, persistent, asynchronous memory for the team. It lets agents with access read the same specifications, decisions, issues, PRs, and handoffs. It does **not** automatically dispatch tasks to other AIs, guarantee notifications, provide live agent-to-agent chat, or share hidden conversation memory. A human or orchestration system must assign work and ensure the next agent has repository access.

## 7. Human owner interaction

Explain GitHub actions in plain language. For every PR, tell the owner what changed, why, what was actually tested, what remains uncertain, and whether any action is required. Do not ask the owner to perform technical Git operations beyond a clearly explained review/merge decision.
