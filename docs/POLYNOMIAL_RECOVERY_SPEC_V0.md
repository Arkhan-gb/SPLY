# Polynomial Recovery Specification v0

- **Status:** Draft for independent review; not yet accepted.
- **Date:** 2026-12-28.
- **Scope authority:** ADR-0001 (accepted).
- **Implementation status:** Not authorized by this draft.
- **Related:** `docs/MATHEMATICAL_FOUNDATIONS.md`, `docs/RESEARCH_ROADMAP.md`, `docs/reviews/2026-12-28-phase-zero-review.md`.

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

If there are fewer than \(d+1\) distinct input values and the observations are mutually consistent at repeated inputs, there are infinitely many polynomials in \(\mathcal P_d\) satisfying them. This includes the edge case \(d=0\): one distinct input is sufficient to determine a constant polynomial.

These statements concern uniqueness only inside the declared class \(\mathcal P_d\). They do not prove that the polynomial is the unique possible function or the true generating law outside that assumption.

## 3. Proposed input contract

The following is the proposed v0 wire format, subject to review:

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

### 3.1 Rational syntax

- A rational is encoded as a JSON string containing either an integer (for example, `"0"`, `"-12"`) or a fraction `"p/q"` (for example, `"3/5"`, `"-7/4"`).
- The denominator must be nonzero.
- The proposed canonical form has a positive denominator and coprime numerator/denominator; integers are represented without `/1`.
- Decimal JSON numbers and floating-point values are rejected. They do not express exact rational input reliably.
- Parsing must use integer arithmetic; no binary floating-point conversion is permitted in the exact path.

### 3.2 Structural validation

- `degree_bound` must be a nonnegative integer, not a boolean, string, or floating-point value.
- `observations` must be a finite array of two-element arrays.
- Each coordinate must satisfy the rational-string grammar above.
- Empty observations are syntactically valid but mathematically insufficient for every degree bound.
- Input size, degree, and rational bit-length limits must be explicit configuration/resource limits, not silent truncation.

Malformed syntax or structure returns `INVALID_INPUT`. Exceeding a configured resource/input limit returns a separately identified limit outcome, not `INCONSISTENT_DATA`.

## 4. Repeated input values

Normalize observations by their exact rational x-coordinate:

- Repeated pairs with the same x and same y are redundant. The proposed policy is to deduplicate them for solving while preserving original input in the report.
- The same x paired with different y values is a contradiction and returns `INCONSISTENT_DATA`.
- The number of distinct x-values, not the raw number of rows, determines whether there is enough information for uniqueness.

The normalization step must be deterministic and must not use approximate equality.

## 5. Classification and required behavior

Apply the following decision order:

1. Validate the input syntax and configured limits. Return `INVALID_INPUT` or `RESOURCE_LIMIT` as applicable.
2. Group observations by exact x. If any x has more than one distinct y, return `INCONSISTENT_DATA`.
3. Let \(m\) be the number of distinct x-values.
4. If \(m<d+1\), return `INSUFFICIENT_DATA`. Under the stated class, consistent observations in this case admit multiple solutions.
5. If \(m\geq d+1\), construct the unique degree-\(\leq d\) interpolant from any deterministic selection of \(d+1\) distinct points, then check it against every supplied distinct observation.
6. If every observation matches exactly, return `RECOVERED` with the polynomial and uniqueness claim. Otherwise return `INCONSISTENT_DATA`.

The selection order must be deterministic (for example, preserve first occurrence after exact duplicate normalization) and recorded for reproducibility. Correctness must not depend on the order chosen.

## 6. Proposed output contract

Successful recovery:

```json
{
  "status": "RECOVERED",
  "degree_bound": 3,
  "distinct_x_count": 4,
  "polynomial": {
    "coefficient_order": "ascending",
    "coefficients": ["1/2", "0", "1", "0"]
  },
  "claims": {
    "matches_all_observations": "VERIFIED",
    "degree_at_most_bound": "VERIFIED",
    "unique_in_declared_class": "VERIFIED"
  }
}
```

The example is illustrative of the schema, not a benchmark result.

- Coefficients are ordered from \(a_0\) to \(a_k\) for \(p(x)=\sum_{j=0}^{k}a_jx^j\).
- Coefficients are exact canonical rationals.
- Trailing zero coefficients are removed. The zero polynomial is represented by the single coefficient `["0"]`; its reported degree is `null` (or an explicitly documented equivalent convention).
- The output must include the declared degree bound and enough metadata to reproduce the claim.
- A non-success result must not contain a purported verified polynomial. It should include a stable status and a concise machine-readable reason.
- Diagnostic details must not expose internal exceptions as if they were mathematical conclusions.

Proposed status vocabulary:

| Status | Meaning |
|---|---|
| `RECOVERED` | A unique polynomial in the declared class was returned and verified. |
| `INSUFFICIENT_DATA` | Consistent observations do not uniquely determine a member of the declared class. |
| `INCONSISTENT_DATA` | No polynomial in the declared class satisfies all observations, or repeated x-values conflict. |
| `INVALID_INPUT` | The input violates the contract. |
| `RESOURCE_LIMIT` | A declared resource/input limit prevented a conclusion. |
| `INTERNAL_ERROR` | An unexpected operational failure occurred; no mathematical conclusion is implied. |

Search outcome and claim verification are separate concepts. Do not overload `UNVERIFIED` to mean both “not checked” and “checked but undecidable.” For this restricted exact polynomial task, the verifier should be able to decide the specified claims exactly; if it cannot complete, report an operational/unknown state explicitly.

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

When there are more than \(d+1\) distinct observations, use a deterministic subset of \(d+1\) points to obtain the candidate and evaluate it exactly at every remaining point. A linear-system formulation over \(\mathbb Q\) may be included as an additional reference implementation.

No baseline should be described as novel. The purpose is to establish correctness and performance reference points.

## 8. Independent verification

The verifier is a separate component and must not rely on the reconstruction routine's success flag or internal intermediate state.

It receives:
- the original input observations;
- the declared degree bound;
- the candidate coefficient vector;
- the claim(s) being checked.

It independently checks:

1. Every coefficient is a valid exact rational.
2. The coefficient vector is in canonical form.
3. The polynomial's degree is at most \(d\).
4. Exact evaluation at every original observation equals its supplied y-value.
5. The uniqueness claim is justified by at least \(d+1\) distinct x-values and the uniqueness theorem.

The verifier should import no reconstruction implementation code. Shared low-level rational parsing, if unavoidable, must be minimized and documented; tests should include independently constructed verifier inputs and known-answer cases.

A verified interpolation establishes consistency and uniqueness within \(\mathcal P_d\), not the true origin of the observations or generalization outside them.

## 9. Evaluation protocol

### 9.1 Dataset generation

Use a deterministic synthetic generator with recorded seed and version. Generate a hidden polynomial by sampling:

- degree \(k\) from a declared range with \(0\leq k\leq d_{max}\);
- rational coefficients with declared numerator and denominator bit-length bounds;
- distinct rational x-values from declared sampling families.

Store the hidden polynomial only in the evaluator's private expected-answer record. Do not pass it to the reconstruction process or verifier as an input hint.

The generator specification, seed, generated cases, and expected outputs must be versioned so another contributor can reproduce the suite.

### 9.2 Required case families

The frozen evaluation suite must include:

- Degree zero, zero polynomial, constant and sparse polynomials.
- Degree exactly at the declared bound and degree below the bound.
- Exactly \(d+1\) distinct observations.
- More than \(d+1\) observations, both consistent and inconsistent.
- Fewer than \(d+1\) distinct x-values.
- Repeated identical observations.
- Conflicting y-values at a repeated x.
- Negative, zero, integer, and fractional x-values.
- Negative, zero, integer, and fractional coefficients.
- Large numerator/denominator bit lengths within declared limits.
- Input permutations to test order independence.
- Boundary values for configured degree, input-size, and resource limits.
- Malformed rational strings, zero denominators, and malformed structures.

### 9.3 Sampling designs and interpretation

Report the sampling design explicitly. Do not rely on a generic random train/test split.

Separate these experiments:

- **Interpolation/recovery:** observations supplied to the solver; exact coefficient comparison against the hidden synthetic polynomial.
- **Consistency:** extra supplied observations test whether one degree-bounded polynomial explains all points.
- **Off-grid evaluation:** additional points generated from the same hidden polynomial are used to test the recovered candidate. This validates the implementation against the synthetic generator assumption; it is not proof that arbitrary real-world observations arose from that polynomial.
- **Adversarial/structured placement:** include regularly spaced, clustered, negative, fractional, and otherwise structured rational x-values to reveal dependence on point placement.

For any fixed set of observations, other function classes may agree at every observed point and differ elsewhere. Do not claim general function identification.

## 10. Metrics and resource budgets

Primary correctness metrics:

- Exact coefficient-vector match for generated, uniquely determined cases.
- Correct status classification for insufficient, inconsistent, invalid, and resource-limited cases.
- Exact verification success for every returned candidate.
- Zero false `RECOVERED` results.
- Deterministic output for identical normalized input and configuration.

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
6. The implementation milestone has measurable correctness requirements: 100% exact classification and recovery on the frozen in-scope suite, zero false successful recoveries, and reproducible reports.
7. Runtime and memory are measured against named baselines on a declared environment; numeric performance thresholds are approved only after baseline measurements.
8. Resource limits and expected behavior at each limit are explicit.

Passing these gates authorizes a separate implementation plan; it does not itself claim the implementation exists or that future broader discovery is solved.

## 12. Security and engineering constraints

- Never pass untrusted user input to `sympy.sympify` or other expression evaluators that may execute code.
- Parse rational values using a narrow, explicit grammar.
- Avoid unrestricted symbolic expression parsing in v0.
- Keep reconstruction, verification, input/output, and benchmark generation separable.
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

## 14. Open decisions for review

1. Accept or amend the proposed rational string grammar and canonical-input requirement.
2. Accept or amend duplicate-observation normalization.
3. Confirm the proposed status names and output schema.
4. Choose whether Lagrange, Newton, or both are required baseline implementations.
5. Set provisional degree, coefficient bit-length, and dataset-size ranges for the first frozen suite.
6. Choose the reference environment and measurement method for runtime and peak memory.
7. Decide whether an independent engineering reviewer should inspect security and component boundaries before implementation.
8. Approve measurable performance budgets only after baseline measurements exist.

## 15. Review checklist

A reviewer should attempt to falsify the specification by checking:

- the uniqueness and insufficiency statements, including \(d=0\);
- repeated-x and conflicting-observation classification;
- consistency classification for exactly \(d+1\) versus more than \(d+1\) distinct points;
- canonical zero-polynomial and coefficient output;
- exact arithmetic throughout parsing, interpolation, evaluation, and verification;
- independence of verifier and generator;
- whether the evaluation suite can accidentally leak the hidden polynomial;
- whether every status has an unambiguous mathematical or operational meaning;
- whether performance claims are tied to a reproducible environment.

**No implementation or experiment is claimed by this document.** It is a draft specification for review.
