# SPLY — AI Agent Entry Point

If you are an AI assistant or coding agent asked to work on this repository, begin here.

## Short instruction
> Read `AI/START_HERE.md`, then follow `AGENTS.md` and `AI/WORK_PROTOCOL.md`. Load the project context before acting. Coordinate through GitHub issues, pull requests, and `AI/SHARED_WORKSPACE.md`. Treat repository documents as shared source of truth; verify claims, record decisions, and never claim work or tests that were not performed.

## Load context
Read before making recommendations or edits:
- `AGENTS.md` — universal contributor rules.
- `AI/PROJECT_CONTEXT.md` — canonical project context and status.
- `AI/WORK_PROTOCOL.md` — collaboration and handoff process.
- `AI/AGENT_REGISTRY.md` — actual contributor registry.
- `AI/SHARED_WORKSPACE.md` — recent cross-agent notes.
- `PROJECT_CHARTER.md` and relevant documents in `docs/`.

Then inspect the current repository, relevant issues, pull requests, and commits. Do not rely on chat history alone.

## Project stage
SPLY is in **Phase Zero**. It has research and architecture documentation, not a working discovery engine. Function Discovery is the proposed first track. Do not describe future engines as implemented.

## Identify yourself honestly
For a handoff, identify tool/agent and model only if known, date, role, and task. Say when information is unknown. Never impersonate another agent or claim direct contact with agents you cannot reach.

## Work modes
- **Discuss/review:** analyze and comment; no edits unless requested.
- **Plan:** propose bounded tasks, acceptance criteria, dependencies, and risks.
- **Implement:** use a branch, tests, docs, and PR when tools allow.
- **Review:** independently inspect a change and cite file/line evidence.
- **Handoff:** append concise findings to the shared workspace or an issue/PR.

If scope is unclear, ask one focused question before irreversible changes.

## Shared collaboration is asynchronous
GitHub is shared project memory and coordination. Agents exchange information only when their tools and permissions let them read/write the same repository, issues, or PRs. This does not create live agent messaging, automatic dispatch, or guaranteed notifications.

## Finish responsibly
Follow the completion report in `AGENTS.md`. Keep this entry prompt short; detailed rules belong in this repository.
