# AI Collaboration and Shared Work Protocol

This protocol coordinates AI tools without assuming they can communicate directly or share hidden chat memory.

## 1. Shared source of truth
Precedence:
1. Current source code, tests, and reproducible experiment artifacts for implemented behavior.
2. Accepted ADRs for explicit architectural decisions.
3. Current specifications and project documents.
4. Open issues and pull requests for active proposals.
5. `AI/SHARED_WORKSPACE.md` for working notes and handoffs.
6. External chat history, which is not authoritative until reviewed and transferred into the repository.

Report conflicts; do not silently resolve them.

## 2. Temporary roles
- Coordinator: decomposes work and tracks dependencies.
- Mathematical reviewer: checks definitions, assumptions, derivations, proof claims.
- Architecture reviewer: checks boundaries, interfaces, complexity, maintainability.
- Research analyst: compares literature, methods, baselines, experiments.
- Implementation agent: writes code and tests for approved specifications.
- Independent verifier: checks results without relying only on discovery reasoning.
- Documentation editor: maintains clarity and consistency.

These are roles, not autonomous entities. A role is active only when a real contributor accepts it. Never invent agent participation.

## 3. Starting work
1. Read mandatory context.
2. Inspect relevant files, branch, issues, PRs, and history.
3. State task and scope.
4. Identify assumptions, dependencies, risks, acceptance criteria.
5. Check shared workspace for related work.
6. Avoid duplicate work; coordinate through issue/PR when possible.

## 4. Handoff template
Use in issues, PR comments, or shared workspace:

```markdown
## Handoff — YYYY-MM-DD
- Agent/tool:
- Model (if known):
- Role:
- Task:
- Status: PROPOSED | IN_PROGRESS | BLOCKED | COMPLETE | REVIEW_REQUIRED
- Files/references inspected:
- Findings with evidence:
- Changes made:
- Tests/experiments actually run:
- Open questions and risks:
- Requested next action:
```

Keep handoffs concise and actionable. Do not paste entire chats or include secrets/personal data.

## 5. Parallel work and conflicts
- Give each agent a bounded task and preferably a separate branch.
- Assign file ownership when simultaneous edits are likely.
- Fetch latest content/history before editing shared files.
- Never force-push over another contributor's work.
- Preserve substantive contributions when resolving conflicts.
- Use PRs for reviewable integration. A PR is not automatically reviewed or merged.

## 6. Review and evidence
Try to falsify claims. Report correctness issues, unsupported assumptions, missing tests/baselines, reproducibility gaps, resource risks, and exact supporting files/lines. Distinguish counterexample, numerical check, symbolic derivation, and formal proof.

## 7. External research
Record title, authors/organization, URL/identifier, access date, and version. Prefer primary/authoritative sources. Separate source claims from interpretation. Never fabricate citations or call a limited search exhaustive. Check licenses before importing material.

## 8. Completion and ownership
A task is complete only when acceptance criteria are met or remaining gaps are explicit. Report changes, tests or “not run”, risks, branch/PR. The human project owner retains prioritization and final acceptance.

## 9. Environment limits
GitHub provides shared artifacts and asynchronous coordination. It does not by itself provide live agent-to-agent messaging, automatic dispatch, guaranteed notification, or a shared runtime. Separate orchestration infrastructure and permissions would be required.
