# Polynomial Recovery Specification v0

- **Version:** 0.2
- **Status:** Draft for independent review; not yet accepted.
- **Date:** 2026-12-28.
- **Scope authority:** ADR-0001 (accepted).
- **Implementation status:** Not authorized by this draft.
- **Related:** `docs/MATHEMATICAL_FOUNDATIONS.md`, `docs/RESEARCH_ROADMAP.md`, `AI/STRATEGIC_REVIEW_BOARD.md` (review of 2026-12-28, findings F1–F5 and F8).
- **Changes from 0.1:** degree-bound warning and redundant-point count; formal input grammar; resource limits; certificates for negative results; corrected output example; reference classification for evaluation.

## 1. Purpose

Define a bounded, reproducible calibration problem for the first SPLY experiment: determine and recover a univariate polynomial with rational coefficients from finite, exact, noise-free rational observations, subject to a declared maximum degree.

This experiment measures exact representation, reconstruction, classification of input cases, and independent verification. It is not evidence of general function discovery, scientific model discovery, or a novel polynomial interpolation algorithm. Exact interpolation is a known mathematical baseline.

## 2. Mathematical problem

Let the input observations be a finite sequence

\[
D=((x_1,y_1),\ldots,(x_n,y_n)),\qquad x_i,y_i\in\mathbb Q,
\]

and let the declared degree bound be an integer \(d\geq 0\).

The candidate class is

\[
\mathcal P_d=\{p\in\mathbb Q[x]:\deg(p)\leq d\}.
\]

The task is to determine which of the following applies:

1. **Unique recovery:** exactly one member of \(\mathcal P_d\) satisfies every observation; return it.
2. **Insufficient information:** at least one consistent polynomial exists, but the observations do not determine a unique member of \(\mathcal P_d\).
3. **Inconsistent observations:** no member of \(\mathcal P_d\) satisfies every observation.
4. **Invalid input:** the input violates the syntactic or structural contract.
5. **Resource-limited/operational failure:** the computation cannot complete within the declared resource budget. This is not a mathematical conclusion.

### 2.1 Uniqueness theorem

If there are at least \(d+1\) distinct input values \(x_i\), then at most one polynomial of degree at most \(d\) can satisfy all observations. If such a polynomial exists, it is unique.

If there are fewer than \(d+1\) distinct input values and the observations are mutually consistent at repeated inputs, there are infinitely many polynomials in \(\mathcal P_d\) satisfying them. For \(d=0\), this case means no observations at all; one distinct input already determines a constant.

### 2.2 What the degree bound does and does not give

Let \(m\) be the number of distinct x-values and \(r=m-(d+1)\) the number of **redundant points**.

- With \(r=0\), every consistent input has exactly one interpolant in \(\mathcal P_d\), whatever the y-values are. The data cannot contradict the degree bound.
- With \(r>0\), the data passed \(r\) checks. This still does not prove the bound: \(x^3-x\) sampled at \(-1,0,1\) with \(d=1\) has \(r=1\) and fits the zero polynomial.

`RECOVERED` is always unique within \(\mathcal P_d\). It equals the generating object **only if** that object belongs to \(\mathcal P_d\).

These statements concern uniqueness only inside the declared class \(\mathcal P_d\). They do not prove that the polynomial is the unique possible function or the true generating law outside that assumption.

## 3. Input contract

The input is one JSON object, encoded as UTF-8 without a byte-order mark:

```json
{
  "degree_bound": 3,
  "observations": [
    ["0", "1/2"],
    ["1", "3/2"],
    ["2", "9/2"],
    ["3", "19/2"]
  ]
}
```

It has exactly the two keys shown. Duplicate keys, unknown or missing keys, `NaN` and `Infinity` are rejected. JSON whitespace (including a final newline) is allowed around the object; any other trailing content is rejected. A parser failure of any kind, including excessive nesting, is `INVALID_INPUT`. The grammar of §3.1 applies to the decoded string, after JSON escapes.

### 3.1 Rational grammar

A coordinate is a JSON string whose **whole** content matches, using ASCII characters only:

```
0 | -?[1-9][0-9]* | -?[1-9][0-9]*/([2-9]|[1-9][0-9]+)
```

In the fraction form, numerator and denominator must also be coprime. Non-canonical input is **rejected, not normalised** (owner decision, 2026-12-28).

| Accepted | Rejected |
|---|---|
| `0`, `-12`, `1/2`, `-7/4` | `-0`, `007`, `+1`, `2/4`, `5/1`, `0/3`, `1/0`, `1/-2`, ` 1`, `1_000`, `1.5`, non-ASCII digits, a trailing newline |

A regular-expression library's `^...$` or `\d` must not be assumed to implement this. Parsing uses integer arithmetic only.

### 3.2 Structure

- `degree_bound` is a JSON number literal matching `0|[1-9][0-9]*`. Booleans, strings, `-0`, `3.0` and `3e0` are rejected.
- `observations` is an array of arrays of exactly two strings.
- An empty `observations` array is valid and yields `INSUFFICIENT_DATA`.

### 3.3 Resource limits (provisional)

| Limit | Provisional value | Applies to |
|---|---|---|
| `MAX_INPUT_BYTES` | 65,536 | raw input, before parsing |
| `MAX_DEGREE_BOUND` | 16 | `degree_bound` |
| `MAX_ROWS` | 200 | rows, including duplicates |
| `MAX_DIGITS` | 30 | decimal digits of each numerator and denominator |
| `MAX_OUTPUT_BITS` | 200,000 | bit length of each output numerator and denominator |

A value equal to a limit is allowed. Exceeding one returns `RESOURCE_LIMIT` with the limit's name. Limits are configurable so that tests can lower them; the configuration is recorded in every report.

Check order: input bytes; JSON parsing and structure; `degree_bound`; row count; then each string in document order: (a) longer than `2*MAX_DIGITS+2` characters → `RESOURCE_LIMIT`; (b) grammar fails → `INVALID_INPUT`; (c) a digit run longer than `MAX_DIGITS` → `RESOURCE_LIMIT`; (d) not coprime → `INVALID_INPUT`. Oversized integer literals are detected by length, before conversion. `MAX_OUTPUT_BITS` is checked only on coefficients that are written in the result (the polynomial or the `TWO_SOLUTIONS` vectors), never on an unreported candidate, so row order cannot change the status.

The implementation must be able to write any number within `MAX_OUTPUT_BITS`. For example, Python refuses integer-to-string conversion above 4,300 digits unless configured.

**Basis for the values.** `docs/reviews/2026-12-28-spec-v0.2-limit-measurements.py` timed naive `Fraction` arithmetic on random inputs (one seed, one 2-core cloud machine, Python 3.13.18). At d=16 with 30 digits, the largest coefficient had 27,626 bits and the estimated time for 200 rows was 3.0 s. At d=32 with 100 digits it had 356,356 bits and the estimate for 1,000 rows was about 55 minutes. These are samples, not bounds. The values must be revisited after baseline measurements.

A wall-clock or memory budget is not yet set. When one exists, it also yields `RESOURCE_LIMIT`, and such results are exempt from the determinism requirement.

## 4. Repeated input values

Group observations by their exact rational x-coordinate. Rows are identified by their 0-based position in the input:

- Repeated pairs with the same x and same y are redundant. The proposed policy is to deduplicate them for solving. The result does not echo the input; row indices refer to it.
- The same x paired with different y values is a contradiction and returns `INCONSISTENT_DATA`.
- The number of distinct x-values, not the raw number of rows, determines whether there is enough information for uniqueness.

The normalization step must be deterministic and must not use approximate equality.

## 5. Classification and required behavior

Apply in this order:

1. Validate limits and syntax (§3). Return `RESOURCE_LIMIT` or `INVALID_INPUT`.
2. If some x has two different y-values, return `INCONSISTENT_DATA` with a `CONFLICT` certificate `[i, k]`: \(k\) is the lowest-index row whose y differs from that of the first row with the same x, and \(i\) is that first row.
3. Let \(m\) be the number of distinct x-values. The distinct rows are the first occurrence of each x, in input order.
4. If \(m<d+1\), return `INSUFFICIENT_DATA` with a `TWO_SOLUTIONS` certificate.
5. Otherwise interpolate the first \(d+1\) distinct rows and evaluate the result at every other distinct row.
6. If all match, return `RECOVERED` with \(r=m-(d+1)\). If \(r=0\), include the warning `DEGREE_BOUND_UNTESTED` (owner decision, 2026-12-28).
7. If one does not match, return `INCONSISTENT_DATA` with a `DEGREE_VIOLATION` certificate built from the first \(d+1\) distinct rows and the first row that does not match.

The mathematical result must not depend on row order. Selected rows and certificates may, and are deterministic for a given input.

## 6. Output contract

```json
{
  "status": "RECOVERED",
  "degree_bound": 3,
  "row_count": 4,
  "distinct_x_count": 4,
  "polynomial": {
    "coefficient_order": "ascending",
    "coefficients": ["1/2", "0", "1"],
    "degree": 2
  },
  "selected_rows": [0, 1, 2, 3],
  "redundant_points": 0,
  "warnings": ["DEGREE_BOUND_UNTESTED"],
  "claims": {
    "matches_all_observations": "VERIFIED",
    "degree_at_most_bound": "VERIFIED",
    "unique_in_declared_class": "VERIFIED"
  },
  "limits": {
    "MAX_INPUT_BYTES": 65536,
    "MAX_DEGREE_BOUND": 16,
    "MAX_ROWS": 200,
    "MAX_DIGITS": 30,
    "MAX_OUTPUT_BITS": 200000
  }
}
```

The example illustrates the schema; it is not a benchmark result.

- Output rationals follow the grammar of §3.1 (digit limits of input do not apply).
- `coefficients` lists \(a_0\) to \(a_k\) with trailing zeros removed. The zero polynomial is `["0"]` with `"degree": null`.
- `warnings` is always present and may be empty.
- `selected_rows` lists only the \(d+1\) rows used for interpolation.
- `status`, `warnings` and `limits` appear in every result. `degree_bound`, `row_count` and `distinct_x_count` appear in the three mathematical outcomes.
- `polynomial`, `selected_rows`, `redundant_points` and `claims` appear only in `RECOVERED`. `certificate` appears only in the two negative mathematical outcomes.
- Other results carry a `reason`: the limit name for `RESOURCE_LIMIT`; for `INVALID_INPUT`, `BAD_JSON` (not parseable JSON, including a byte-order mark, `NaN` or `Infinity`), `BAD_STRUCTURE` (duplicate, unknown or missing keys, wrong types or shapes, bad `degree_bound` form) or `BAD_RATIONAL`; `UNEXPECTED_FAILURE` or `VERIFICATION_FAILED` for `INTERNAL_ERROR`.
- Internal exception text is never presented as a mathematical conclusion.

### 6.1 Certificates

For `INSUFFICIENT_DATA`, two different polynomials of degree at most \(d\) that both fit every row:

```json
{"kind": "TWO_SOLUTIONS", "first": ["0", "1"], "second": ["0", "0", "1"]}
```

(\(d=2\), rows \((0,0),(1,1)\).) Construction: `first` is the interpolant of the \(m\) distinct rows (zero if \(m=0\)); `second` is `first` plus \(\prod(x-x_i)\), which is 1 if \(m=0\). Both have degree at most \(d\) because \(m\le d\). Two solutions imply infinitely many.

For a repeated x with different y:

```json
{"kind": "CONFLICT", "rows": [0, 1]}
```

For data that need a degree above \(d\):

```json
{"kind": "DEGREE_VIOLATION", "rows": [0, 1, 2]}
```

(\(d=1\), rows \((0,0),(1,1),(2,4)\).) The \(d+2\) rows have distinct x and a nonzero divided difference of order \(d+1\), so no polynomial of degree at most \(d\) fits them.

Status vocabulary:

| Status | Meaning |
|---|---|
| `RECOVERED` | One polynomial in the declared class fits, and it was verified. |
| `INSUFFICIENT_DATA` | More than one fits; certificate verified. |
| `INCONSISTENT_DATA` | None fits; certificate verified. |
| `INVALID_INPUT` | The input violates §3. |
| `RESOURCE_LIMIT` | A declared limit prevented a conclusion. |
| `INTERNAL_ERROR` | Operational failure or failed verification; no mathematical conclusion. |

Search outcome and claim verification are separate concepts.

## 7. Reconstruction methods and baselines

The following are reference methods to compare; selection of the production method remains open pending review and implementation design.

### 7.1 Exact Lagrange interpolation

For \(d+1\) distinct points, construct

\[
p(x)=\sum_{i=0}^{d} y_i
\prod_{\substack{0\leq j\leq d\\j\ne i}}
\frac{x-x_j}{x_i-x_j}.
\]

All arithmetic must remain in \(\mathbb Q\). This is a transparent correctness baseline, though naive polynomial expansion can cause coefficient growth.

### 7.2 Exact Newton interpolation

Construct the divided-difference representation and convert it to the canonical coefficient vector using exact rational arithmetic. This is a second baseline with a different computational structure.

### 7.3 Consistency check

When there are more than \(d+1\) distinct observations, obtain the candidate from the first \(d+1\) (§5) and evaluate it exactly at every remaining one. A linear-system formulation over \(\mathbb Q\) may be included as an additional reference implementation.

No baseline should be described as novel. The purpose is to establish correctness and performance reference points.

## 8. Independent verification

The verifier is a separate component and must not rely on the reconstruction routine's status or intermediate state. It receives the original input, the limits and the proposed result. It counts distinct x-values itself.

| Result | The verifier checks |
|---|---|
| `RECOVERED` | canonical coefficients; degree \(\le d\); exact match at every row; \(m\ge d+1\); `selected_rows`, `redundant_points`, warning and `claims` as §5 and §6 require. |
| `INSUFFICIENT_DATA` | both vectors canonical, different, of degree \(\le d\), and matching every row. |
| `CONFLICT` | two valid row indices with equal x and different y. |
| `DEGREE_VIOLATION` | \(d+2\) valid row indices with distinct x; its own divided difference of order \(d+1\) is nonzero. |

For every mathematical result it also checks every other field of §6 against its own reading of the input and limits (`degree_bound`, `row_count`, `distinct_x_count`, `polynomial.degree`, `coefficient_order`, `limits`, `warnings`), and rejects missing or extra fields.

If a check fails, the final result is `INTERNAL_ERROR` with `VERIFICATION_FAILED`.

The verifier imports no reconstruction code. A shared rational parser is allowed only if documented and tested separately, because an error there would not be caught by the verifier. `INVALID_INPUT` and `RESOURCE_LIMIT` carry no certificate and are covered by tests.

A verified result establishes a statement about the supplied rows and \(\mathcal P_d\), not the origin of the observations.

## 9. Evaluation protocol

### 9.1 Reference classification

The expected status of a case depends only on the input and the limits, never on what a hidden generator intended. A **false `RECOVERED`** is a `RECOVERED` result where the reference status differs, or whose coefficients differ from the reference.

For generated cases, the reference follows from construction:

| Construction (hidden \(p\) of degree \(k\)) | Expected status |
|---|---|
| \(k\le d\), \(m\ge d+1\), no y changed | `RECOVERED`, equal to \(p\) |
| \(m<d+1\), no conflicting rows | `INSUFFICIENT_DATA` |
| \(k\le d\), \(m\ge d+2\), exactly one distinct row's y changed | `INCONSISTENT_DATA` |
| \(k>d\), \(m\ge\max(k+1,d+2)\) | `INCONSISTENT_DATA` |
| \(k>d\), \(m=d+1\) | `RECOVERED`; coefficients from the oracle below (they differ from \(p\)) |

Changing a y-value when \(m=d+1\) gives another consistent input, so it must not be labelled inconsistent. For the zero polynomial, treat \(k\) as below every bound. The case \(k>d\), \(d+2\le m\le k\) can go either way (§2.2). Its reference, and the coefficients for \(k>d\), \(m=d+1\), are computed by an exact linear-system solver over \(\mathbb Q\), written separately from the reconstruction and verifier.

Cases where the reference is `RECOVERED` but differs from the hidden polynomial are reported separately as **assumption violations**. They are not solver errors.

### 9.2 Dataset generation

Use a deterministic generator with recorded seed and version: degrees, rational coefficients with declared size bounds, and distinct x-values from declared sampling families. The hidden polynomial stays in the evaluator's private record and is never given to the solver or verifier. The declared `degree_bound` must not always equal the hidden degree.

In addition to the frozen suite, run property tests with fresh, recorded seeds, to limit overfitting to a visible suite.

### 9.3 Required case families

- Degree zero, zero polynomial, constant and sparse polynomials.
- Hidden degree below, equal to and above the declared bound.
- \(m\) equal to 0, \(d\), \(d+1\) and \(d+2\) or more.
- More than \(d+1\) observations, both consistent and inconsistent.
- The §2.2 example, where an out-of-class polynomial fits despite \(r>0\).
- Repeated identical rows; conflicting y at a repeated x.
- Negative, zero, integer and fractional x-values and coefficients.
- Each limit of §3.3 at its value and just above it.
- Input permutations.
- Every accepted and rejected form in §3.1; malformed JSON, duplicate and unknown keys.
- Wrong results and certificates fed directly to the verifier, which must reject them.

### 9.4 Sampling and interpretation

Report the sampling design. Include regularly spaced, clustered, negative and fractional x-values. Once coefficients match exactly, evaluation at further points adds no mathematical evidence; keep it only as a differential test of the evaluation code.

## 10. Metrics and resource budgets

Primary correctness metrics:

- Exact coefficient-vector match for generated, uniquely determined cases.
- Correct status classification for insufficient, inconsistent, invalid, and resource-limited cases.
- Exact verification success for every returned candidate.
- Zero false `RECOVERED` results, as defined in §9.1.
- Every certificate accepted by the verifier, and every deliberately wrong one rejected.
- Deterministic output for identical input and configuration (except time or memory budget results).

Operational metrics:

- Wall-clock runtime, with environment and repetitions recorded.
- Peak memory, with measurement method recorded.
- Input size, degree bound, distinct point count, and rational bit lengths.
- Counts of each status and failure category.

Do not set a universal runtime or memory threshold before a reference environment and baseline measurements are recorded. First publish the environment and baseline curves; then approve explicit budgets. A timeout is a resource outcome, never evidence that no polynomial exists.

## 11. Proposed acceptance criteria for Phase Zero exit

The following are proposed gates for owner and reviewer approval, not yet accepted project policy:

1. The specification is reviewed by an independent mathematical reviewer and an engineering reviewer.
2. Input, normalization, status, and output contracts have no unresolved blocking ambiguity.
3. The frozen deterministic suite and its generator are specified and reproducible.
4. Exact Lagrange or Newton reference behavior is fully defined; preferably both are compared.
5. Independent verifier responsibilities and separation are documented.
6. The implementation milestone has measurable correctness requirements: 100% exact classification and recovery on the frozen in-scope suite and recorded property-test seeds, zero false successful recoveries, and reproducible reports.
7. Runtime and memory are measured against named baselines on a declared environment; numeric performance thresholds are approved only after baseline measurements.
8. Resource limits and expected behavior at each limit are explicit.

Passing these gates authorizes a separate implementation plan; it does not itself claim the implementation exists or that future broader discovery is solved.

## 12. Security and engineering constraints

- Never pass untrusted user input to `sympy.sympify` or other expression evaluators that may execute code.
- Parse rational values using a narrow, explicit grammar.
- Avoid unrestricted symbolic expression parsing in v0.
- Keep reconstruction, verification, reference oracle, input/output, and benchmark generation separable.
- Record dependency versions, environment, seeds, and commands for every reported experiment.
- Do not add a shared framework or broad architecture abstractions until a second use case demonstrates the need.

## 13. Explicit non-goals

This specification does not cover:

- noisy or approximate observations;
- floating-point input as an exact source;
- irrational or transcendental functions;
- multivariate polynomials;
- rational functions, piecewise functions, or unrestricted symbolic expressions;
- causal inference or scientific adequacy;
- theorem proving, P vs NP, or claims of general mathematical discovery;
- a production API, CLI, database, or user interface.

These may be considered in later, separately specified research tracks.

## 14. Decisions

Decided by the owner on 2026-12-28 (approving the recommendations for this draft; this does not accept the specification):

- With exactly d+1 distinct points, return `RECOVERED` with a warning.
- Reject non-canonical rationals instead of normalising them.

Still open:

1. Accept the duplicate-row policy, status names, output schema and certificates.
2. Accept or amend the provisional limits of §3.3.
3. Choose whether Lagrange, Newton, or both are required baselines.
4. Set the size and distributions of the first frozen suite, within §3.3.
5. Choose the reference environment and measurement method.
6. Arrange an independent review of this version by a different contributor.
7. Approve performance budgets after baseline measurements exist.

## 15. Review checklist

A reviewer should attempt to falsify the specification by checking:

- the uniqueness and insufficiency statements, including \(d=0\);
- repeated-x and conflicting-observation classification;
- consistency classification for exactly \(d+1\) versus more than \(d+1\) distinct points;
- canonical zero-polynomial and coefficient output;
- exact arithmetic throughout parsing, interpolation, evaluation, and verification;
- certificate construction and verification, including \(m=0\);
- the reference classification table of §9.1;
- independence of verifier and generator;
- whether the evaluation suite can accidentally leak the hidden polynomial;
- whether every status has an unambiguous mathematical or operational meaning;
- whether performance claims are tied to a reproducible environment.

**No implementation or experiment is claimed by this document.** It is a draft specification for review.
