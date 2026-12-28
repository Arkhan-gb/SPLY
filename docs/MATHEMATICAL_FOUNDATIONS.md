# Mathematical Foundations — Initial Research Specification

**Status:** Draft for review. The first problem class is approved in ADR-0001; this document still needs a complete v0 specification.

## 1. Approved first problem class

The first experimental target is exact recovery of **univariate polynomials over the rational numbers (Q)** from finite, exact, noise-free observations.

Represent the observations as
`D = {(x_i, y_i)}_{i=1}^n`,
where each `x_i` and `y_i` is rational and represented exactly. The problem includes a declared maximum degree `d` and asks whether the observations are consistent with a polynomial in `Q[x]` of degree at most `d`.

The v0 specification must define:
- Exact input syntax and rational-number representation.
- Whether repeated input values `x_i` are rejected, merged, or treated as consistency constraints.
- Required behavior when fewer than `d+1` distinct input values are supplied.
- Required behavior when observations are inconsistent with every polynomial of degree at most `d`.
- Whether the task is to return coefficients, an expression, or both.
- How the implementation reports uniqueness relative to the declared class and degree bound.

For distinct rational inputs, a polynomial of degree at most `d` is uniquely determined by at least `d+1` exact observations if such a polynomial exists. Fewer observations do not generally determine a unique member of that class. This statement is conditional on the declared polynomial class and degree bound; it does not identify a unique function among all possible functions.

The first target excludes noisy/approximate observations, irrational or transcendental functions, multivariate polynomials, and unrestricted symbolic expressions.

## 2. Non-identifiability

Finite observations generally do not determine a unique function. Many functions may agree at all observed points and differ elsewhere. Candidate ranking is conditional on the declared hypothesis class and scoring rule. Simplicity is an inductive bias, not proof. Additional observations can distinguish alternatives.

Even exact recovery of a polynomial within `Q[x]` and a declared degree bound does not establish that this polynomial is the unique possible generating function without those assumptions.

## 3. Evidence and verification

Evidence dimensions must not be treated as a single ordered scale:
- **Input consistency:** whether the returned polynomial matches every supplied observation exactly.
- **Class/degree validity:** whether the candidate belongs to `Q[x]` and has degree at most `d`.
- **Uniqueness claim:** whether the stated conditions mathematically guarantee at most one candidate in the declared class.
- **Independent exact verification:** whether a separate verifier checks the candidate against the original exact observations and constraints.
- **Generalization:** not established merely by exact interpolation; claims outside the observed points require explicit assumptions and separate evaluation.
- **Scientific adequacy:** outside the scope of this first calibration experiment.

The v0 specification must state exactly which claims are verified and by what method. A successful interpolation must not be described as discovering the true generating law without qualification.

## 4. Equivalence and domains

For the initial polynomial class, equivalent expressions can be compared through exact coefficient representation or another specified exact normal form. The specification must define canonical output and equality semantics. Broader expression classes, domains with singularities, branch behavior, piecewise functions, and complex values are out of scope for v0.

## 5. Independent verification

Discovery proposes candidates; verification evaluates explicit claims using a separate implementation or method where practical. The verifier should not rely on the candidate generator's internal success flag. A timeout, unsupported operation, or unresolved check remains unknown, not rejected.

## 6. Result and search states

Keep search outcome separate from verification status. The specification should distinguish at least:
- A candidate was found.
- No candidate was found within the declared method and budget.
- The input was inconsistent with the declared polynomial class and degree bound.
- The input was insufficient to identify a unique candidate under the declared policy.
- An error or resource limit prevented a conclusion.

Potential verification states include `VERIFIED`, `UNVERIFIED`, `REJECTED`, and `UNKNOWN`, but their exact claim-level semantics must be defined before implementation.

## 7. Baselines, evaluation, and resource measurement

The evaluation protocol must include exact-arithmetic baselines, with Lagrange or Newton interpolation as candidate reference methods to assess. It must define:
- Synthetic data generation and fixed random seeds where randomness is used.
- Degree distribution and coefficient ranges.
- Number and placement of sample points.
- Cases with insufficient points, repeated inputs, inconsistent observations, and boundary degrees.
- Separate sampling designs where interpolation, off-grid evaluation, or extrapolation is being tested.
- Exact correctness criteria, runtime, peak memory, and resource limits.
- Reproducibility requirements and benchmark reporting.

A generic random train/test split is not sufficient if the sampling design makes competing functions indistinguishable. For the polynomial calibration task, exact algebraic correctness is primary; off-grid or extrapolation tests must be interpreted relative to the declared polynomial assumption.

## 8. Future domains

Integral Discovery must distinguish finding an antiderivative in a chosen class, an elementary antiderivative, special-function forms, and nonexistence within a precisely defined class. Theorem Discovery must distinguish conjecture generation from proof; examples do not prove universal claims. These are future tracks, not part of the first implementation.

## 9. Open Phase Zero questions

1. What exact input format and rational representation should be used?
2. What is the policy for repeated `x_i), insufficient observations, and inconsistent observations?
3. What output representation and canonical form should be required?
4. Which exact-arithmetic baseline implementations will be used?
5. What benchmark sizes, degree ranges, coefficient distributions, and sample placements are appropriate?
6. Which metrics and resource budgets are required, and what thresholds constitute acceptance?
7. How will the independent verifier be separated from candidate generation?

Resolve these questions and review the v0 specification before implementation.
