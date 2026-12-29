# Independent Adversarial Review Request — Polynomial Recovery Specification v0.2

**Project:** SPLY — Mathematical & Scientific Discovery System  
**Target:** `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md`, version 0.2  
**Baseline commit:** `39fba2ac8cd78de7eebee97386fe09dde97bb087`  
**Review status:** Requested; not yet performed  
**Implementation gate:** CLOSED

## Mission

Perform an independent attempt to falsify the v0.2 specification. Do not edit the specification, implement software, or treat the author's previous review as authoritative. Your job is to find mathematical errors, ambiguous contracts, incorrect classifications, security/resource weaknesses, and invalid evaluation assumptions.

## Required repository inspection

Before reviewing:
1. Inspect the live repository, current `main`, commit SHA, branches, PRs, issues, and recent changes.
2. Read `AGENTS.md`, `AI/START_HERE.md`, `AI/PROJECT_CONTEXT.md`, `AI/NEXT_ACTIONS.md`, `AI/WORK_PROTOCOL.md`, ADR-0001, the complete v0.2 specification, prior reviews, and the strategic review board.
3. Confirm whether the target file has changed since the baseline commit. Review the current version and state the exact SHA.
4. If GitHub access is unavailable, state that limitation and do not claim repository inspection.

## Attack surface

Try to refute, at minimum:

### Mathematics and classification
- Uniqueness and insufficiency claims for every (d\ge0), especially (d=0), empty data, and repeated x-values.
- Classification for exactly (d+1) distinct x-values and for more than (d+1).
- Whether the proposed TWO_SOLUTIONS, CONFLICT, and DEGREE_VIOLATION certificates are always constructible and independently checkable.
- Whether the divided-difference certificate is stated precisely enough to avoid indexing or arithmetic mistakes.
- Zero polynomial, constant polynomials, sparse polynomials, and degree conventions.

### Input and output contract
- JSON number lexical validation, duplicate keys, Unicode, escapes, trailing content, parser depth, and preservation of numeric token spelling.
- Rational grammar, canonical form, coprimality, sign handling, and boundary lengths.
- Whether all statuses, reasons, fields, warnings, and certificates are mutually consistent and fully specified.
- Whether output coefficient limits and serialization constraints can fail after computation.

### Resource and security
- Intermediate rational/integer growth, not just final output size.
- Time and memory limits, cancellation, worst-case inputs, and deterministic behavior.
- Whether row order can affect status or resource classification contrary to the contract.
- Whether the independent verifier is sufficiently independent and checks every relevant field.
- Whether the reference oracle and test generator leak hidden answers or share implementation defects.

### Evaluation
- Whether the proposed generated-case expected statuses are mathematically sound.
- Whether the test families cover boundary and adversarial cases.
- Whether performance measurements justify the provisional limits.
- Whether reproducibility instructions are sufficient to reproduce measurements.

## Required report format

For each finding provide:
- ID and severity: BLOCKER / HIGH / MEDIUM / LOW / QUESTION.
- Exact section and quoted short phrase or line reference.
- Classification: confirmed defect / ambiguity / risk / optional improvement.
- Concrete counterexample, derivation, or reproducible demonstration.
- Why it matters.
- Minimal recommended correction.
- Confidence and what would verify the finding.

Also provide:
1. Executive assessment (maximum five sentences).
2. Areas checked and areas not checked.
3. Strong points worth preserving.
4. Findings ranked by severity.
5. A verdict on mathematical correctness.
6. A verdict on implementation readiness.
7. A list of decisions that require the human owner's approval.

## Strict rules

- Do not edit repository files or open a PR unless the human owner separately authorizes it.
- Do not implement the engine.
- Do not merge anything.
- Do not invent calculations, tests, sources, or tool executions.
- Separate mathematical proof, exact computation, empirical measurement, and opinion.
- Do not recommend broad architecture or dependencies without a demonstrated need.
- A finding repeated by multiple reviewers is not automatically correct; show evidence.
- If no defect is found in an area, state what was checked and the limits of that check.

## Final handoff

End with exactly one concrete next action for the project owner. The owner decides whether findings are accepted and whether a revised specification is commissioned. **This review request does not authorize implementation.**
