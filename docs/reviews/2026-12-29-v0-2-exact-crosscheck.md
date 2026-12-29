# Exact-arithmetic cross-check for polynomial recovery spec v0.2

- Date: 2026-12-29
- Baseline: `main` at `efb3542e2fd33b5f2dcd3b17eddc19f40f999171`.
- Specification: v0.2, `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md`.
- Scope: documentation/research artifact only. No production implementation or specification change.
- Status: preliminary exact-arithmetic differential experiment; not a formal proof and not an external independent review.

## Methods compared

1. Full rational Vandermonde linear-system solution using Gaussian elimination over `fractions.Fraction`.
2. Newton divided-difference interpolation on the first (d+1) distinct observations, followed by exact evaluation at every remaining distinct observation.

Both methods separately normalize repeated x-values and detect conflicting y-values. They return a mathematical classification and, when recovered, exact monomial coefficients. They do not implement the v0.2 JSON parser, resource-limit behavior, output schemas, or certificate verifier.

## Results actually run

- 10 named fixtures: all matched their expected classification and each other.
- 120 permutations of a five-point degree-2 fixture: one invariant mathematical result and coefficient vector.
- Integers above (2^{53}): both methods recovered exactly (1+2x).
- 5,000 deterministic random rational cases, seed `20261229`: zero disagreements.

Random-case classification counts:

| Classification | Cases |
|---|---:|
| DEGREE_VIOLATION | 1,548 |
| TWO_SOLUTIONS | 1,477 |
| CONFLICT | 1,535 |
| RECOVERED | 440 |
| **Total** | **5,000** |

Run the experiment with:

```sh
python3 docs/reviews/2026-12-29-v0-2-exact-crosscheck.py
```

Expected final line: `RESULT: ALL CHECKS PASSED`.

## Interpretation and limitations

- This supports consistency of the two exact formulations over the tested fixtures and generated sample.
- It does not prove correctness for all inputs or establish worst-case time, memory, or intermediate rational-growth bounds.
- The two methods are algorithmically distinct, but are contained in one script and were authored in the same review task. This is not independent implementation by a second team.
- The experiment does not validate canonical conflict-certificate selection, certificate serialization, parser precedence, JSON edge cases, output-size limits, or independent-verifier fault resistance.
- In particular, the multiple-conflict fixture confirms only that both classifiers detect a conflict; it does not settle which valid row pair the specification must require.
- No production engine, parser, verifier, benchmark, or automated project test suite was implemented or run.

## Findings for the next review pass

1. Preserve the mathematical distinctions in v0.2: exactly (d+1) distinct x-values always admit one interpolant in (mathcal P_d); with more points, exact consistency must be checked.
2. Keep the hidden-degree band (k>d), (d+2\le m\le k) oracle-classified per concrete dataset; hidden degree alone does not determine the answer.
3. Continue Gate C separately: adversarial numerator/denominator growth, 29/30/31-digit boundaries, degree-bound lexical parsing, and memory/temporary-allocation behavior remain untested.
4. Keep the implementation gate CLOSED.

## Files

- `2026-12-29-v0-2-exact-crosscheck.py`: reproducible exact-arithmetic experiment.
- This report: method, results, and limitations.
