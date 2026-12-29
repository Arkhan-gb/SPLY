# Shared AI Workspace and Handoffs

Asynchronous handoff log, not a live chat room. Append dated entries; do not erase another contributor's entry. Keep notes evidence-based and useful. The current operational task is maintained in `AI/NEXT_ACTIONS.md`.

---

## 2026-12-28 — Initial repository inspection and documentation foundation
- **Agent/tool:** ChatGPT via connected GitHub integration.
- **Role:** Repository inspection and Phase Zero documentation setup.
- **Status:** Documentation proposal created on a review branch; owner review required.
- **Inspected:** `README.md`, `PROJECT_CHARTER.md`, repository root, repository metadata.
- **Findings:** README initially contained only a title. Charter was a substantive v0.1 Phase Zero draft. No source code or implementation directories appeared in the root listing.
- **Files in proposed documentation set:** README, AGENTS, AI entry point/context/protocol/registry/workspace, mathematical foundations, architecture, roadmap, ADR, .gitignore.
- **Tests/experiments:** No software tests or mathematical experiments run; documentation-only changes.
- **Open items:** Owner review and merge; review Charter and proposed architecture/research sequence.
- **Next action:** Review Phase Zero documents as a coherent set before creating implementation code.

## Handoff — 2026-12-28 — Claude Phase Zero review
- **Agent/tool:** Claude.
- **Model:** Claude Sonnet 5.6.
- **Role:** Mathematical and architecture reviewer.
- **Task:** Independent review of Phase Zero documents.
- **Status:** REVIEW_REQUIRED.
- **Inspected:** all tracked files at `d3fa162`, commit history, PR #1, issue list.
- **Findings:** see `docs/reviews/2026-12-28-phase-zero-review.md` (F1–F11). Blocking: task definition, evaluation sampling, grammar. PR #1 was merged after this handoff.
- **Changes made:** added review and reproduction script; no reviewed document edited.
- **Experiments actually run:** `python3 docs/reviews/2026-12-28-nonidentifiability.py`. No test suite existed.
- **Requested next action:** owner to choose v0 task and grammar, then draft specification.

## Owner decision — 2026-12-28
- **Decision owner:** Project owner.
- **Status:** ACCEPTED.
- **Decision:** exact recovery of univariate polynomials over Q from finite, exact, noise-free rational observations as the first experimental target, with an explicit maximum degree bound.
- **Scope boundary:** narrow calibration problem, not arbitrary function discovery. No implementation until the v0 input/output contract, edge-case behavior, evaluation protocol, baselines, metrics, resource budgets, and acceptance criteria are specified and reviewed.
- **Recorded in:** ADR-0001, PROJECT_CONTEXT, and MATHEMATICAL_FOUNDATIONS.
- **Tests/experiments:** none; documentation-only decision record.
- **Next action at the time:** draft and independently review the v0 specification.

## Handoff — 2026-12-28 — Polynomial Recovery Specification v0
- **Agent/tool:** ChatGPT via connected GitHub integration.
- **Model:** GPT-6.
- **Role:** Specification author and repository coordinator.
- **Task:** Draft the mathematical and experimental specification before implementation.
- **Status:** REVIEW_REQUIRED; draft is not accepted and does not authorize implementation.
- **Repository state inspected:** main, PRs #1–#3, Phase Zero review, roadmap, work protocol, ADR-0001.
- **Changes made:** added `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md` through PR #4; PR #4 was merged.
- **Specification topics:** formal problem, uniqueness, input/output proposals, repeated x behavior, statuses, exact Lagrange/Newton baselines, independent verifier, deterministic synthetic evaluation, metrics, resource budgets, proposed exit criteria, security, non-goals, open decisions.
- **Tests/experiments:** no software tests or polynomial recovery experiments run; documentation-only.
- **Open questions:** see section 14 of the specification, including canonical rational input, status/output contract, baselines, initial ranges, and reference environment.
- **Requested next action:** independent mathematical and engineering/security review; consolidate findings and revise spec. Do not implement yet.

## Handoff — 2026-12-28 — Persistent multi-agent continuity protocol
- **Agent/tool:** ChatGPT via connected GitHub integration.
- **Model:** GPT-6.
- **Role:** Repository coordinator and documentation editor.
- **Task:** Make the next actions and team handoff process explicit and mandatory for every future contributor.
- **Status:** PROPOSED; awaiting owner review and merge.
- **Repository state inspected:** PRs #1–#4; `AGENTS.md`; `AI/START_HERE.md`; `AI/PROJECT_CONTEXT.md`; `AI/WORK_PROTOCOL.md`; `AI/AGENT_REGISTRY.md`; previous shared workspace; roadmap; ADR-0001; polynomial spec.
- **Changes proposed:** add `AI/NEXT_ACTIONS.md`; make it the operational handoff; update entry point, canonical context, work protocol, and shared workspace; correct stale immediate priorities; explicitly gate implementation on independent review and owner acceptance.
- **Tests/experiments:** not run; documentation-only.
- **Open questions:** owner review of the proposed continuity protocol. GitHub cannot automatically dispatch work to other AIs or guarantee they receive notifications; each AI must be given repository access and the task.
- **Requested next action:** review and merge this PR if the owner agrees; then assign the first independent review of the polynomial specification.

## Handoff — 2026-12-28 — Claude, specification v0 review
- **Agent/tool:** Claude.
- **Model:** Claude Sonnet 5.6.
- **Role:** Mathematical and engineering/security reviewer.
- **Task:** Review of the polynomial recovery specification v0 (NEXT_ACTIONS tasks 1 and 2).
- **Status:** REVIEW_REQUIRED.
- **Branch / PR:** `docs/spec-v0-independent-review`.
- **Files and repository state inspected:** `main` at `537f778`; see the board entry.
- **Findings with evidence:** `AI/STRATEGIC_REVIEW_BOARD.md`, entry of 2026-12-28 (F1–F8; blockers F1, F2).
- **Changes made:** board entry, check script, registry row, this handoff. Specification not edited.
- **Tests/experiments actually run:** `python3 docs/reviews/2026-12-28-spec-v0-checks.py`.
- **Open questions, risks, and owner decisions needed:** the two questions in the board entry. One model wrote both reviews; a different reviewer should check F1–F5. NEXT_ACTIONS not changed, pending owner acceptance.
- **Requested next action:** draft specification v0.2 resolving F1–F5, documentation only.

## Handoff — 2026-12-28 — Claude, specification version 0.2
- **Agent/tool:** Claude.
- **Model:** Claude Sonnet 5.6.
- **Role:** Specification author.
- **Task:** Revise the polynomial recovery specification for review findings F1–F5 and F8.
- **Status:** REVIEW_REQUIRED; not accepted; implementation not authorized.
- **Branch / PR:** `docs/spec-v0-2`.
- **Files and repository state inspected:** `main` at `568c714` (PR #7 merged).
- **Owner input:** approved drafting with two recommendations: warn at exactly d+1 points; reject non-canonical rationals. Recorded in the board decision register.
- **Changes made:** specification 0.2; limit-measurement script; NEXT_ACTIONS, PROJECT_CONTEXT and board decision register updated. F6 (other document drift) and F7 (branch protection) not addressed.
- **Tests/experiments actually run:** the limit-measurement script; an ad hoc check that the JSON examples parse, the grammar table holds and the examples' arithmetic is right. No engine or test suite exists.
- **Adversarial check:** a separate subagent of the same model read the draft and reported eight defects in the output contract and evaluation table; all were edited. The edits were not re-reviewed, and this does not replace an independent reviewer.
- **Open questions and risks:** provisional limits rest on single-seed samples; section 14 of the specification.
- **Requested next action:** a different contributor or model tries to falsify version 0.2.
