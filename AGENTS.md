# Repository instructions for AI agents and contributors

These rules apply to every contributor, human or automated.

## Mandatory reading
1. `AI/START_HERE.md`
2. `AI/PROJECT_CONTEXT.md`
3. `AI/WORK_PROTOCOL.md`
4. Relevant technical documents
5. Current source, tests, issues, pull requests, and recent history relevant to the task

Do not assume prior chat history is available. The repository is the shared source of truth.

## Truthfulness and scientific standards
- Distinguish **implemented**, **specified**, **proposed**, **experimental**, and **unknown**.
- Never claim tests, benchmarks, proofs, code execution, or integrations that were not actually performed.
- Finite observations generally do not uniquely identify a function or model.
- Separate numerical fit, generalization, symbolic equivalence, formal proof, and empirical scientific validity.
- State assumptions, domains, constraints, units, provenance, and uncertainty.
- A failed search is not proof of nonexistence. A tool's inability to prove a claim is not its disproof.
- Discovery and verification must be independent enough to reduce confirmation bias.
- Prefer reproducible experiments, explicit baselines, held-out data, and measured resource budgets.

## Engineering
- Do not implement before the specification and acceptance criteria are clear.
- Keep modules cohesive and interfaces explicit; avoid speculative abstractions and needless dependencies.
- Add tests for behavior and edge cases with every implementation change. Never weaken tests merely to pass.
- Keep documentation synchronized with actual behavior.
- Never commit credentials, tokens, private keys, or secrets.

## Collaboration
- Inspect branch and current files before editing.
- Prefer focused branches and pull requests over direct changes to main.
- Do not merge your own PR unless the owner explicitly directs it.
- Record material decisions as ADRs in `docs/decisions/`.
- Use `AI/SHARED_WORKSPACE.md` for concise, dated handoffs.
- Treat other agents' output as proposals, not authority. Verify independently.
- Do not overwrite another agent's work; fetch the latest version first.

## Scope
Current stage: Phase Zero. Function Discovery is the proposed first track. Do not silently start other engines. The old experimental files `alpha.py` and `beta.py` are out of scope: do not recover, reuse, repair, or base new design on them.

## Completion report
State what you inspected, changed, tested (exact commands/results, or “not run”), remaining risks/questions, and branch/PR references.
