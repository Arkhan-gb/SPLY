# Phase Zero blocker and decision matrix — polynomial recovery v0.2

- Date: 2026-12-29
- Baseline: `main` at `efb3542e2fd33b5f2dcd3b17eddc19f40f999171`
- Scope: reconcile the v0.2 draft with research proposals in open PRs #12–#21
- Status: coordinator synthesis for review; not an accepted specification or owner decision
- Implementation gate: CLOSED

## 1. Executive finding

The mathematical core of the first experiment is sufficiently narrow and well understood: exact recovery/classification of univariate rational polynomials under a declared degree bound. The remaining blockers are predominantly contract and assurance questions, not a need for a more sophisticated interpolation algorithm.

The current v0.2 draft must not be implemented as-is. Several important engineering semantics are either provisional or underspecified, and some cross-document proposals are not yet owner decisions. The next productive step is to resolve a small set of normative contracts, then freeze a test corpus and obtain the required independent reviews.

This matrix is a synthesis of repository material, not an independent external review. No external reviewer participation or test execution is claimed here.

## 2. Priority matrix

Priority meanings:
- **P0 — blocking:** must be resolved before the specification can be accepted or safely implemented.
- **P1 — required before implementation plan is approved:** needed for reproducible, meaningful evidence.
- **P2 — defer:** useful but not necessary for the first bounded experiment.

| ID | Priority | Topic | Current problem | Required resolution |
|---|---|---|---|---|
| C1 | P0 | Configuration contract | Limits are configurable and recorded in reports, but the input has exactly two keys and no normative channel for supplying the configuration. Architecture proposals pass limits separately, but v0.2 does not define the interface. | Define one authoritative configuration channel, defaults, validation, serialization, and whether the configuration is trusted or user-supplied. Hash and record the effective configuration. |
| C2 | P0 | Parser and precedence | v0.2 says any JSON parser failure is INVALID_INPUT, while oversized numeric tokens must be detected before conversion and resource limits have ordered precedence. Huge valid JSON integer tokens, malformed tokens, nesting, duplicate keys, and parser implementation limits can otherwise produce runtime-dependent outcomes. | Normatively define lexical parsing stages and precedence for raw-byte limit, JSON lexical validity, structure, degree token, row count, rational token length/grammar/digit limits, and duplicates. Define oversized-but-valid numeric token behavior explicitly. |
| C3 | P0 | Operational vs mathematical statuses | v0.2 groups resource-limited/operational failure in §2, but later distinguishes RESOURCE_LIMIT and INTERNAL_ERROR. Timeouts, memory kills, crashes, verifier failures, and deterministic declared limits do not have one fully consistent contract. | Separate deterministic input/output limit results from runner/operational outcomes. A timeout, crash, kill, or infrastructure error must never be reported as a mathematical classification. Define status ownership and precedence. |
| C4 | P0 | Output contract and bounds | v0.2 bounds coefficient bit lengths but has no output-byte cap. Verifier acceptance of semantically valid certificates requires checking the actual received output, not relying only on producer construction bounds. The exact schema/reason vocabulary is incomplete across statuses. | Define complete per-status schemas, exact required/forbidden fields, canonical serialization rules if byte determinism is required, output-byte limit, and validation order. Apply numeric limits to all relevant returned numeric values, including certificates. |
| C5 | P0 | Verifier input and independence | v0.2 permits a shared rational parser if separately tested; later research proposes a separate parser and explicit common-mode fault model. It is unclear which independence tier is mandatory. | Choose a minimum fault model: verifier receives original input bytes and output bytes; define parser sharing allowed, shared arithmetic/dependencies, and what claims the resulting independence evidence supports. |
| C6 | P0 | Certificate semantics | Certificate families are described, but producer determinism, semantic acceptance, exact row-index constraints, and verifier resource limits need a single normative contract. | Define certificate schemas and mathematical predicates. Producer may be deterministic while verifier accepts any valid certificate in schema, if explicitly chosen. Verifier must bound its own work and reject malformed or oversized output safely. |
| C7 | P1 | Oracle authority | A reference solver is proposed for expected classifications, but an oracle is not automatically ground truth. Agreement between two implementations can share errors. | Freeze oracle roles: hand-derived fixtures, exact linear-system oracle, structurally different interpolation/residual oracle, and witness checker. Define provenance and disagreement handling; never decide by majority vote. |
| C8 | P1 | Frozen test corpus | Required case families exist, but the exact fixture set, raw bytes, expected outcomes, seeds, generator version, and suite hash are not frozen. | Create immutable fixtures with expected result provenance, exact raw input bytes, configuration, expected status/certificate properties, and suite hash. Keep hidden generator metadata inaccessible to candidate and verifier. |
| C9 | P1 | Resource assurance | Empirical samples and theoretical bounds exist in review drafts, but neither alone establishes runtime or memory ceilings. The v0.2 limits are provisional and no wall-clock/memory budget is set. | Preserve theoretical and empirical evidence separately. Choose a named reference environment, measurement method, repeated runs, and explicit budgets only after baseline curves. |
| C10 | P1 | Independent review | The required independent mathematical and engineering reviews have not been demonstrated in the repository state inspected for this synthesis. Self-review and model-to-model comments are not automatically independent evidence. | Obtain reviews from contributors who did not author the spec, record exact version/commit reviewed, conflicts of interest, findings, and disposition. |
| C11 | P1 | Reproducible artifacts | The proposal identifies manifests, hashes, logs, commands, environment, and provenance, but no normative run-manifest schema or retention policy exists. | Define minimum run manifest and artifact retention for the calibration experiment. Flat immutable files are sufficient initially; no database is justified yet. |
| C12 | P2 | Process isolation | It remains open whether candidate, verifier, and oracles must run as separate processes. Process separation alone does not establish algorithmic independence. | Defer final deployment decision until threat model and resource contract are accepted. Begin with logical boundaries; use process isolation only where it mitigates a stated risk. |
| C13 | P2 | Broader SPLY abstractions | General expression languages, graph/knowledge systems, learning, plugins, services, and broad scientific ontology are not needed for this experiment. | Defer until a second concrete use case demonstrates need. |

## 3. Normative decisions that should be made together

The following choices are coupled and should not be resolved in isolated documents:

### D1 — Effective configuration

Recommended contract:
- raw mathematical input remains the two-key JSON object described by the spec;
- execution limits are supplied through a separately versioned configuration object/interface;
- effective configuration is validated, canonicalized for recording, hashed, and attached to every run;
- the solver and verifier receive exactly the same effective configuration bytes or canonical representation;
- tests can lower limits without changing the mathematical input.

This is a recommendation, not an owner decision.

### D2 — Parsing and deterministic precedence

Recommended stages:
1. Enforce raw input byte cap before parsing.
2. Validate JSON lexical syntax while preserving numeric tokens needed for exact lexical checks.
3. Reject malformed JSON, invalid UTF-8, duplicate keys, forbidden constants, and trailing content.
4. Validate object keys and structural shapes.
5. Validate the degree token lexically, then apply its numeric limit without unsafe unbounded conversion.
6. Apply row-count limit.
7. Process rational strings in document order using a single explicit rule for token length, grammar, digit count, and coprimality.
8. Return deterministic input classification only after these stages.

The exact mapping of every boundary case to INVALID_INPUT or RESOURCE_LIMIT must be written as a table and tested. A host JSON library's exception behavior must not define the contract.

### D3 — Mathematical result vs runner result

Recommended separation:
- Mathematical/input statuses: RECOVERED, INSUFFICIENT_DATA, INCONSISTENT_DATA, INVALID_INPUT, deterministic RESOURCE_LIMIT.
- Verification outcome: accepted, rejected, or unable to verify, with claim-level findings.
- Runner outcome: completed, timeout, memory limit, crash, cancelled, or infrastructure failure.

A verifier rejection means the proposed output is not accepted; it does not automatically establish the opposite mathematical result. A runner failure is not a mathematical status.

### D4 — Output and verifier contract

Recommended minimum:
- one normative schema per status;
- exact field sets and types, with unknown/extra fields rejected;
- output-byte cap checked before full semantic processing where possible;
- numeric bit limits applied to every output rational, not only values produced by the reference construction;
- verifier receives original input bytes, effective configuration, and proposed output bytes;
- verifier independently parses and validates both inputs;
- semantic certificate validity need not require producer-canonical certificate choice, provided the schema and mathematical predicate are normative.

### D5 — Evidence and oracle hierarchy

Recommended minimum:
- hand-derived fixtures for elementary cases and edge conditions;
- exact rational linear-system oracle;
- a structurally different exact interpolation plus residual-check oracle;
- witness checker that validates claims directly, without calling oracle solve/classify routines;
- disagreements remain unresolved and are investigated, never settled by voting;
- record shared dependencies and common-mode limitations.

## 4. What is already mathematically settled

Within the declared class \(\mathbb Q[x]\) and degree bound \(d\):
- at least \(d+1\) distinct x-values imply at most one fitting polynomial;
- if fewer than \(d+1\) distinct x-values are mutually consistent, there are infinitely many fitting polynomials in the class;
- repeated x with different y is an immediate contradiction;
- with exactly \(d+1\) distinct x-values, every assignment of y-values has a unique interpolant of degree at most d, so those points cannot test whether the hidden source had higher degree;
- with additional distinct points, exact residual checks can establish consistency or inconsistency with the bounded polynomial class.

These statements do not identify a unique function outside the declared class and assumptions.

## 5. What the existing evidence does and does not establish

| Evidence | Supports | Does not establish |
|---|---|---|
| Exact cross-check script in PR #13 | Agreement of two implemented rational methods on the recorded fixtures and generated sample | Formal proof, parser correctness, verifier independence, worst-case resource bounds |
| Coefficient/intermediate bounds in PRs #14–#16 and #19 | Conditional mathematical upper bounds under stated assumptions and operation sequences | Actual implementation conformance, runtime/memory bounds, all possible algorithms or certificates |
| Verification/test strategy in PR #17 | A useful separation of roles and adversarial test plan | An implemented verifier or executed mutation suite |
| Contract analysis in PR #18 and #19 | Identifies decisions and failure modes requiring normative treatment | Owner acceptance or an independently implemented parser/verifier |
| Oracle assurance in PR #20 | Distinguishes candidate, verifier, and evaluation oracle responsibilities | Proven oracle reliability or harness integrity |
| Architecture proposal in PR #21 | A narrow logical architecture that avoids premature platform engineering | Accepted architecture or implementation authorization |

No implementation or end-to-end experiment is claimed.

## 6. Recommended order of work

1. Resolve D1–D4 as one coherent contract revision; these are the P0 blockers.
2. Update the v0.2 draft into a new candidate version without silently merging proposal text or changing accepted ADR scope.
3. Freeze status schemas, parser precedence fixtures, output limits, and certificate predicates.
4. Resolve D5 and freeze the corpus and run manifest.
5. Obtain independent mathematical and engineering reviews against the exact candidate commit.
6. Consolidate findings and obtain explicit owner acceptance.
7. Only then prepare a separate implementation plan and request implementation authorization.

Do not create code, select a technology stack, or merge research drafts as a substitute for these gates.

## 7. Owner decisions intentionally not assumed

This document does not decide:
- the exact parser-independence tier;
- final status names or whether operational outcomes are represented in JSON or runner metadata;
- final input/output byte limits;
- the final configuration transport;
- whether both oracle implementations are mandatory in every run;
- process isolation and artifact retention;
- acceptance of the v0.2 mathematical and output policies.

These remain owner decisions after the technical consequences are clear.

## 8. Scope and provenance

This matrix synthesizes:
- the live v0.2 specification on `main`;
- the review and experiment proposals in open draft PRs #12–#20;
- the minimal architecture proposal in open draft PR #21;
- the current operational handoff in `AI/NEXT_ACTIONS.md`.

At the time of preparation, PRs #12–#21 were open drafts and PR #21 had no comments or submitted reviews. Their content is proposal material, not accepted repository policy. This synthesis itself has not received an external independent review.

**Implementation gate remains CLOSED.**
