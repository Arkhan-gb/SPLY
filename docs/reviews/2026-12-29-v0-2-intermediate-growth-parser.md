# Intermediate rational growth and parser-boundary observations

- Date: 2026-12-29
- Baseline: `main` at `efb3542e2fd33b5f2dcd3b17eddc19f40f999171`.
- Specification: v0.2, unchanged.
- Scope: bounded exploratory stress experiment and parser-contract observation.
- Status: preliminary; measurements are environment-specific, not worst-case guarantees.

## Experiment

The accompanying script uses exact `fractions.Fraction` arithmetic and Newton divided differences. It does not implement the SPLY parser, engine, verifier, or resource-limit policy.

### Results actually observed

Environment: Python 3.13.5, Linux.

| Case | Observed result |
|---|---:|
| 30 generated cases, degree 16, 17 distinct rational x-values, numerator/denominator inputs up to 30 decimal digits | maximum observed intermediate rational bit length: 27,796; median: 27,567 |
| 200 consistent observations, degree 16, 30-digit rational inputs | interpolation intermediate maximum: 7,967 bits |
| Same 200-row case, evaluating the remaining 183 observations | evaluation intermediate maximum: 3,203 bits |
| Same 200-row case, final coefficient maximum | 100 bits |
| Same 200-row case, elapsed time | 0.1954 seconds |
| Same 200-row case, Python `tracemalloc` peak | 69,166 bytes |

All exact-equality assertions passed. The script prints its own measurements; wall-clock and memory values will vary by machine and runtime.

These results demonstrate why output coefficient size and temporary arithmetic size must be treated separately. They do **not** establish a worst-case upper bound. The 30-case sample is small and does not prove that the current 200,000-bit output cap or any operational budget is safe.

## Parser boundary observation

The specification's input limit permits up to 65,536 raw bytes, and `degree_bound` is a JSON integer with a maximum accepted value of 16. In the tested Python 3.13.5 runtime, the default `json.loads` integer conversion rejects a valid JSON integer token containing 5,000 decimal digits with a `ValueError` because the runtime's default integer-string conversion limit is 4,300 digits.

This exposes a contract ambiguity, not necessarily a defect in every implementation:

- §3.3 says parser failures are `INVALID_INPUT`.
- §3.3 also says exceeding a declared limit returns `RESOURCE_LIMIT`.
- The check order puts JSON parsing before the `degree_bound` limit check.
- The oversized-literal-before-conversion rule is explicit for rational strings, but not fully specified for the JSON numeric token `degree_bound`.

A conforming implementation needs a defined outcome for a syntactically valid, extremely long `degree_bound` token. It could inspect the raw numeric token length before integer conversion and classify it according to an explicit policy. The policy must distinguish malformed JSON from a valid number that exceeds `MAX_DEGREE_BOUND`. Do not silently depend on a runtime-specific integer conversion limit.

## Recommended clarification for review

Before implementation, specify:

1. Whether a syntactically valid `degree_bound` greater than 16 is always `RESOURCE_LIMIT`, regardless of token length.
2. How the parser obtains the numeric lexeme without first converting an arbitrarily long integer.
3. Whether a token longer than an explicit lexical cap is `RESOURCE_LIMIT` or `INVALID_INPUT`.
4. That runtime-specific parser exceptions must not change the public classification for the same input.

This is a proposed clarification only; no owner decision or specification edit was made.

## Limits and next research

- No exhaustive search or worst-case intermediate-growth proof was performed.
- No production algorithm was selected.
- No benchmark threshold was set.
- No engine, verifier, parser, or test suite was implemented.
- The implementation gate remains CLOSED.

Next: independently review the parser classification ambiguity and construct more adversarial rational inputs for intermediate-growth analysis.
