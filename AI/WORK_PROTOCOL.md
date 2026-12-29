# AI Collaboration and Shared Work Protocol

This protocol coordinates AI tools without assuming they can communicate directly or share hidden chat memory.

## 1. Shared source of truth
Precedence:
1. Current source code, tests, and reproducible experiment artifacts for implemented behavior.
2. Accepted ADRs for explicit architectural decisions.
3. Current accepted specifications and project documents.
4. Open issues and pull requests for active proposals.
5. `AI/NEXT_ACTIONS.md` for the current operational task and task order (verify against live repository).
6. `AI/SHARED_WORKSPACE.md` for dated working notes and handoffs.
7. External chat history, which is not authoritative until reviewed and transferred into the repository.

Report conflicts; do not silently resolve them.

## 2. Roles
Coordinator, mathematical reviewer, architecture/security reviewer, research analyst, implementation agent, independent verifier, and documentation editor are task roles, not autonomous agents. A role is active only when a real contributor accepts it. Never invent participation or imply one AI has contacted another.

## 3. Starting every task
1. Inspect the live GitHub repository, current branch/main, relevant files, issues, PRs, and recent commits.
2. Read `AI/START_HERE.md`, `AGENTS.md`, `AI/PROJECT_CONTEXT.md`, `AI/NEXT_ACTIONS.md`, this protocol, and the latest handoffs.
3. State the bounded task, scope, dependencies, assumptions, risks, and acceptance criteria.
4. Check for related work and avoid duplication.
5. Do not edit or implement beyond the owner's authorization and accepted specifications.

## 4. Mandatory handoff
Before ending a task, append a dated entry to `AI/SHARED_WORKSPACE.md`. Update `AI/NEXT_ACTIONS.md` and `AI/PROJECT_CONTEXT.md` whenever the active task, status, decision, or implementation facts change. Update the roadmap/registry when relevant. Never erase previous handoffs.

Use this template:

```markdown
## Handoff — YYYY-MM-DD
- Agent/tool:
- Model (if known):
- Role:
- Task:
- Status: PROPOSED | IN_PROGRESS | BLOCKED | COMPLETE | REVIEW_REQUIRED
- Branch / PR:
- Files and repository state inspected:
- Findings with evidence:
- Changes made:
- Tests/experiments actually run (or “not run”):
- Open questions, risks, and owner decisions needed:
- Requested next action (one concrete task):
```

## 5. Parallel work and conflicts
- Give each contributor a bounded task and preferably a separate branch.
- Assign file ownership when simultaneous edits are likely.
- Fetch latest content/history before editing shared files.
- Never force-push over another contributor's work.
- Preserve substantive contributions when resolving conflicts.
- Use PRs for reviewable integration. A PR is not automatically reviewed or merged.

## 6. Review and evidence
Try to falsify claims. Report correctness issues, unsupported assumptions, missing tests/baselines, reproducibility gaps, resource risks, and exact supporting files/lines. Distinguish counterexample, numerical check, symbolic derivation, and formal proof. Mark every claim as fact, proposal, owner decision, or implemented behavior as appropriate.

## 7. Documentation as a team deliverable
Documentation and handoff are part of task completion, not optional cleanup. Keep canonical context, next actions, registry, roadmap, relevant specification/ADR, and shared workspace consistent with actual repository state. A task is not complete until the next contributor can understand what changed, why, what evidence exists, and exactly what to do next.

## 8. External research
Record title, authors/organization, URL/identifier, access date, and version. Prefer primary/authoritative sources. Separate source claims from interpretation. Never fabricate citations or call a limited search exhaustive. Check licenses before importing material.

## 9. Completion and ownership
A task is complete only when acceptance criteria are met or remaining gaps are explicit. Report changes, tests or “not run”, risks, branch/PR, and one next action. The human project owner retains prioritization and final acceptance.

## 10. Environment limits
GitHub provides shared artifacts and asynchronous coordination. It does not by itself provide live agent-to-agent messaging, automatic task dispatch, guaranteed notifications, or a shared runtime. Separate orchestration infrastructure and permissions would be required.

## 11. Implementation gate
No implementation of polynomial recovery is authorized until the v0 specification and evaluation protocol are independently reviewed, blocking issues resolved, measurable acceptance criteria finalized, and the human owner explicitly accepts the implementation milestone. See `AI/NEXT_ACTIONS.md`.
