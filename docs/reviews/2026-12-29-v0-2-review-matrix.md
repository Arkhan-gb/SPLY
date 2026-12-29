# Review Matrix — Polynomial Recovery Specification v0.2

- **Date:** 2026-12-29
- **Baseline:** `main` at `efb3542e2fd33b5f2dcd3b17eddc19f40f999171` (merge of PR #11).
- **Specification:** `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md`, version 0.2, blob `14610ee4ae88a9f94ecd872be887f53e23ce9d2f`.
- **Status:** Coordinator analysis; not an owner decision; not a v0.3 specification.
- **Implementation gate:** CLOSED.
- **Purpose:** Consolidate the Claude self-review and the independent review reported as Gemini; identify direct specification observations, unresolved interpretations, and reproducible evidence required before any revision.

## 1. Evidence and independence boundaries

### Claude report

Claude authored v0.2 and then reviewed it adversarially. Its report is useful as a self-review and regression checklist, but it is **not independent review of its own specification**. Reported tests and calculations were not reproduced by this coordinator in this task.

Findings retained from that report: P1 runtime/memory gate alignment; P2 large integer cases; P3 frozen/versioned suite; P4 mutation positions; P5 parser boundary classification; P6 conflict-certificate canonicality; P7 output-bit limit rationale; P8 stale documentation references.

### Gemini report

The report identified as Gemini states that it inspected the review request and v0.2 specification, but did not inspect live repository history, governance documents, or the measurement script. Its review is independent of authorship as reported, but its repository/governance scope was limited. Its tests or calculations, if any, are not independently reproduced here.

Findings retained: F-001 certificate/verifier formalization; F-002 determinism and limits; F-003 exact expected status in the ambiguous out-of-class band; F-004 complete output examples; F-005 intermediate growth; F-006 governance review limitation.

### Coordinator work in this entry

- Rechecked current PR history and read the current v0.2 specification, review board, shared workspace, and next-actions document.
- Confirmed PR #11 is merged; the latest commit at this baseline is the merge commit listed above.
- Performed a direct section-by-section textual and mathematical consistency review described below.
- **Not performed:** no engine exists to test; no implementation, benchmark, parser, verifier, or test suite was executed; no Claude/Gemini reported test was reproduced; no worst-case bit-growth proof was completed.

## 2. Consolidated finding matrix

| ID(s) | Topic and v0.2 reference | Original severity | Coordinator disposition | Direct assessment | Evidence still required |
|---|---|---:|---|---|---|
| Gemini F-001; Claude P6 | Certificate schemas, recurrence, canonical indices; §§5, 6.1, 8 (lines 128–141, 184–245) | BLOCKER / LOW | **NEEDS_EVIDENCE + clarification proposed** | The spec defines certificate kinds and some semantic checks, but does not fully specify a canonical serialization/selection rule for every certificate. In particular, when multiple x-groups conflict, §5 identifies a first differing row within a group but does not explicitly select which conflicting x-group wins. The verifier accepts any valid CONFLICT pair, while the producer rule appears more specific. The divided-difference test is named but its recurrence and ordering convention are not written. | Construct multiple-conflict inputs and permutations; decide whether certificates must be canonical or merely valid; write exact schemas and recurrence; mutation-test verifier. |
| Gemini F-002; Claude P1/P5/P7 | Determinism, resource limits, output bit limit; §§3.3, 5, 10 (lines 98–117, 128–140, 310–329) | HIGH / HIGH / LOW | **PARTIALLY CONFIRMED; split into separate questions** | v0.2 already says the mathematical result is row-order invariant, certificates may depend on input order, and time/memory budget outcomes are exempt from determinism. Therefore an unqualified claim that v0.2 requires absolute operational invariance is inaccurate. However, resource outcomes from wall-clock/memory budgets can vary by environment and scheduling; this must be distinguished from deterministic input-limit outcomes. MAX_OUTPUT_BITS constrains reported coefficients, not intermediate arithmetic, and the rationale for the 200,000-bit value is not established as a bound. | Specify separate determinism guarantees; define whether wall-clock and memory budgets are normative or deployment policy; derive conservative intermediate bounds or use an algorithm with enforceable growth controls; justify output cap. |
| Gemini F-003; Claude P3 | Expected status when hidden degree k>d and d+2≤m≤k; §§9.1–9.3 (lines 268–309) | HIGH / MEDIUM | **PARTIALLY CONFIRMED** | The specification correctly acknowledges that this band can be consistent or inconsistent and says the exact linear-system oracle decides it. The remaining reproducibility gap is that the frozen suite, each case's expected status, oracle version, and expected coefficients are not yet concretely published. A generator seed/version alone does not freeze an auditable suite. | Add explicit fixtures with expected status and output; independently compare oracle to a second exact formulation; preserve hidden generator metadata separately from solver input. |
| Gemini F-004 | Complete output examples; §§6–6.1 (lines 142–245) | MEDIUM | **ACCEPTED IN PRINCIPLE; no owner decision** | The main RECOVERED example is complete enough to illustrate that status. Negative certificate examples are partial JSON fragments, and operational/invalid outcomes lack full examples. This is a documentation gap, not evidence of incorrect mathematics. | Add complete valid JSON examples for every status and exact field-presence rules; validate examples against schemas once schemas exist. |
| Gemini F-005; Claude P7/Q2 | Intermediate numerator/denominator growth; §§3.3, 7, 10 (lines 98–117, 247–265, 310–329) | MEDIUM/HIGH; QUESTION | **CONFIRMED AS A REAL UNRESOLVED ENGINEERING RISK** | Input digit caps and output coefficient caps do not themselves bound every intermediate numerator, denominator, temporary polynomial, allocation, or peak memory. The one-machine/one-seed measurements cited by the spec are empirical samples, not worst-case bounds. The exact size and practical severity remain unquantified. | Analyze worst-case growth for candidate algorithms under declared d, row count, and rational bit lengths; benchmark adversarial families; define interruption and temporary-growth semantics. |
| Gemini F-006 | Governance and repository context | QUESTION | **NOT A SPEC DEFECT; SCOPE LIMITATION** | The reviewer explicitly lacked access to governance materials. This is a limitation of that review, not evidence that governance is defective. Current repository documents were inspected by the coordinator, but no full governance re-audit is claimed here. | If governance review is required, assign it as a separate scoped task with files/commit listed. |
| Claude P2 | Integers above 2^53 and near MAX_DIGITS; §9.3 (lines 292–309) | HIGH | **CONFIRMED AS A TEST-COVERAGE GAP** | The required families include integer/fractional values and limit boundaries, but do not explicitly require values around 2^53 or near the 30-digit boundary. Exact arithmetic makes binary floating-point precision regressions particularly important to guard against. | Add fixtures around 2^53, above it, signed extremes, 29/30/31-digit numerators and denominators, with exact expected values/status. |
| Claude P3 | Frozen suite and expected outputs; §§9.2–9.3 (lines 286–309) | MEDIUM | **CONFIRMED AS A REPRODUCIBILITY GAP** | Deterministic generation with a recorded seed/version does not alone guarantee immutable test cases, oracle outputs, or stable suite membership. | Version fixture files, generator, seeds, oracle implementation/version, expected results, and update policy; record checksums. |
| Claude P4 | Mutation positions; §§5, 9.1, 9.3 (lines 128–140, 268–309) | MEDIUM | **VALID COVERAGE IMPROVEMENT** | The spec requires inconsistent cases and permutations, but does not enumerate mutation positions. Mutating an interpolation-selected point versus an excess point exercises different paths and certificate construction. | Add first/middle/last selected-point mutations and first/middle/last excess-point mutations where the case is mathematically inconsistent; verify expected oracle output. |
| Claude P5 | Oversized degree_bound/parser classification; §§3, 3.2–3.3 (lines 76–117) | LOW | **NEEDS_PRECISE_CONTRACT; not yet reproduced** | The spec caps raw bytes first, then says JSON parsing and structure precede degree_bound limit checking. It specifies oversized rational literal handling but does not comparably spell out a lexical pre-conversion length check for a huge JSON integer degree_bound. Since total input is capped at 65,536 bytes, this is bounded in input size but may still cause parser-specific behavior or expensive integer conversion. | Define exact lexical handling of degree_bound and whether overlong integer is RESOURCE_LIMIT or INVALID_INPUT; test 4,301 digits, maximum permitted bytes, leading zeros, exponent notation, booleans, and boundary values. |
| Claude P6 | Canonical conflict certificate; §§5, 8 (lines 128–140, 247–265) | LOW | **CONFIRMED AS SPECIFICATION AMBIGUITY** | §5 selects the first differing row within an x-group, but does not explicitly define how to choose among multiple conflicting groups. §8 accepts any valid conflicting pair. These are not equivalent producer/verifier contracts if canonical output is required. | Choose canonical pair selection (e.g. lexicographically smallest valid pair) or explicitly declare any valid pair acceptable; align producer, verifier, determinism statement, and tests. |
| Claude P7 | MAX_OUTPUT_BITS rationale; §§3.3, 10, 14 | LOW | **UNRESOLVED; DO NOT ACCEPT OR REJECT YET** | The reported estimate that the cap may be overgenerous or unreachable is not a proof. Conversely, the current empirical measurements do not prove the cap is sufficient for all admitted inputs. | Derive a conservative bound for output coefficients and certificates over the full input domain; compare it to the chosen cap and language/runtime serialization constraints. |
| Claude P8 | Stale PR references in context docs | LOW | **REQUIRES CURRENT REPOSITORY SWEEP** | PR #8–#11 have since been created/merged; some historical handoff text intentionally describes earlier snapshots. A blanket replacement would damage historical accuracy. Current operational pointers should be updated, while dated historical entries should remain unchanged. | Search canonical current-state documents for stale present-tense statements; distinguish history from current status before editing. |

## 3. Direct specification observations beyond the review reports

These observations arise from reading v0.2 directly. They are not yet accepted defects; each should be checked against the intended contract.

### D-01 — Conflict certificate selection is underspecified

- **Reference:** §5 step 2; §8 CONFLICT row.
- **Observation:** A dataset may contain more than one x-coordinate with conflicting y-values. The producer rule defines the first row and lowest-index differing row for a given x, but not which x-group to choose if several groups conflict. The verifier only requires a valid pair.
- **Impact:** Two conforming implementations can emit different certificates for the same input. This is compatible with the current statement that certificates may depend on input order, but not with a stronger canonical-output expectation.
- **Proposed resolution:** Explicitly choose one: canonical pair (with a total ordering rule), any valid pair, or deterministic first-conflict traversal. State whether verifier accepts all valid certificates or only the canonical one.

### D-02 — Divided-difference certificate calculation needs an exact recurrence

- **Reference:** §6.1 DEGREE_VIOLATION and §8.
- **Observation:** The spec requires a nonzero divided difference of order d+1 but does not define the recurrence or how certificate row indices are mapped to ordered nodes.
- **Proposed resolution:** Define, for an ordered list of distinct nodes, D[i,0]=y_i and D[i,j]=(D[i+1,j-1]-D[i,j-1])/(x_{i+j}-x_i), with exact rational arithmetic, and state that the certificate's listed row order is the calculation order (or define canonical sorting). This formula is a proposal for review, not an adopted decision.

### D-03 — Degree-bound lexical resource classification needs a rule

- **Reference:** §§3, 3.2, 3.3.
- **Observation:** Rational strings have explicit length-before-conversion checks. The JSON number degree_bound has a grammar and numeric cap, but no equally explicit lexical digit-length rule. Parser behavior for an extremely long integer can vary by implementation.
- **Proposed resolution:** Specify raw-token length handling before integer conversion and exact precedence among MAX_INPUT_BYTES, malformed syntax, and MAX_DEGREE_BOUND.

### D-04 — Resource outcomes need a sharper taxonomy

- **Reference:** §§2, 3.3, 6, 10.
- **Observation:** The spec groups configured input limits, output bit limits, and eventual wall-clock/memory budgets under RESOURCE_LIMIT, while also exempting time/memory-budget results from determinism. These causes differ in reproducibility.
- **Proposed resolution:** Keep public status if desired, but include a stable reason taxonomy (INPUT_BYTES_LIMIT, DEGREE_LIMIT, ROW_LIMIT, LITERAL_DIGITS_LIMIT, OUTPUT_BITS_LIMIT, INTERMEDIATE_BITS_LIMIT, WALL_TIME_BUDGET, MEMORY_BUDGET). State which reasons are deterministic from input/configuration and which depend on runtime environment.

### D-05 — Exact meaning of “independent verifier” should include dependency boundaries

- **Reference:** §8.
- **Observation:** The spec forbids importing reconstruction code but permits a shared rational parser if separately documented/tested. That is a reasonable starting boundary, but independence can be overstated if both components share parsing, canonicalization, arithmetic helpers, or certificate routines.
- **Proposed resolution:** Define a dependency map and fault model: which code may be shared, what is independently implemented, and which shared components receive differential/adversarial tests. Independence is about reducing common-mode failure, not merely separate files.

### D-06 — Output contract should be schema-first, not examples-first

- **Reference:** §§6, 6.1, 8.
- **Observation:** Field-presence rules are described in prose, but exact per-status schemas, JSON types, nullability, ordering/canonicalization, and certificate object constraints are not machine-checkable.
- **Proposed resolution:** Define a normative schema or exhaustive field table for each status, then provide complete examples generated from that contract. Examples must not be the source of truth.

## 4. Mathematical checks that should be preserved

The following statements in v0.2 appear mathematically sound under the stated assumptions:

1. **Uniqueness:** two polynomials of degree at most d agreeing at d+1 distinct rational x-values are identical (§2.1).
2. **Insufficiency:** with m<d+1 distinct x-values and consistent repeated-x observations, infinitely many degree-at-most-d polynomials fit, including d=0,m=0 (§2.1 and §6.1).
3. **Exactly d+1 distinct x-values:** every assignment of y-values has a unique interpolant in P_d; the data cannot falsify the degree bound (§2.2, §9.1).
4. **More than d+1 points:** consistency can be decided by interpolating d+1 distinct points and checking the rest exactly (§5).
5. **Out-of-class generator ambiguity:** k>d and d+2≤m≤k can yield either consistency or inconsistency; the exact input, not hidden generating degree alone, determines the status (§9.1).

These are mathematical assessments of the written claims, not formal proof artifacts or code test results.

## 5. Reproduction and research plan — no implementation yet

Work through these gates in order. Do not begin engine implementation.

### Gate A — Normative contract decisions

1. Decide certificate canonicality and conflict-pair selection.
2. Define exact divided-difference recurrence, node ordering, and verifier checks.
3. Define per-status output schemas and reason taxonomy.
4. Define degree_bound lexical limit and parser precedence.
5. Separate deterministic input/configuration limits from runtime-dependent budgets.
6. Define verifier independence and allowed shared components.

### Gate B — Independent exact reference calculations

Create small, auditable fixtures and compute expected results with two mathematically distinct exact approaches (for example, rational Gaussian elimination and divided differences). Keep this as a specification/evaluation artifact, not production implementation. Include:
- d=0 and empty input;
- repeated identical rows and multiple conflict groups;
- exactly d+1 points for arbitrary y-values;
- k>d with m=d+1, d+2≤m≤k, and m≥k+1;
- zero/sparse polynomials and negative/fractional x-values;
- row permutations and canonical-certificate expectations.

### Gate C — Adversarial numeric/resource analysis

1. Integers around 2^53 and signed values beyond it.
2. Numerator/denominator lengths 29, 30, 31 digits; denominator coprimality boundaries.
3. Degree-bound JSON tokens near MAX_DEGREE_BOUND, very long tokens, and malformed numeric forms.
4. Inputs near MAX_INPUT_BYTES and MAX_ROWS.
5. Worst-case or adversarial rational point sets for coefficient/intermediate growth.
6. Separate output coefficient growth from temporary arithmetic growth and peak-memory growth.
7. Determine whether a deterministic operation-count budget is preferable to wall-clock-only enforcement for reproducibility.

### Gate D — Frozen evaluation suite

Version immutable fixture inputs, expected outputs, oracle source/version, seeds, generator version, and checksums. Define update policy: changing a fixture or expected result requires a reviewed change with rationale. Keep fresh-seed property testing in addition to—not instead of—the frozen suite.

### Gate E — Owner decisions and v0.3

Only after Gates A–D have evidence, present a concise decision register to the owner. Draft v0.3 only after those decisions. The implementation gate remains CLOSED until the owner separately accepts the complete specification, evaluation protocol, Phase Zero criteria, and a bounded implementation plan.

## 6. Explicit non-claims

- No polynomial engine, verifier, parser, benchmark, or automated suite was implemented or tested.
- No reported Claude/Gemini test result is claimed as reproduced.
- No worst-case complexity or bit-growth bound has been proven.
- No review finding has been accepted/rejected by the project owner merely by appearing in this document.
- This document does not authorize implementation or change accepted scope.

## 7. Requested next action

A separate reviewer should audit this matrix against the live v0.2 file and the original Claude/Gemini reports, focusing on whether the coordinator has misclassified any finding or introduced a new ambiguity. The reviewer should not edit v0.2 or implement code; return only evidence-backed corrections and missing cases.
