# Adversarial contract audit: parser precedence and certificate output limits

- Date: 2026-12-29
- Base: `main` at `efb3542e2fd33b5f2dcd3b17eddc19f40f999171`
- Related proposals: PR #16, PR #17, PR #18
- Normative specification examined: `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md`, v0.2
- Status: coordinator audit; proposed clarifications, not accepted policy
- Implementation status: no production code or tests added

## 1. Purpose

This audit attempts to falsify the current parser/status contract and the PR #18 recommendation to accept semantically valid certificates. It records concrete contract boundaries that must be made explicit before v0.3.

The audit does not modify v0.2, accept PR #18 recommendations, or authorize implementation.

## 2. Finding A — oversized degree-bound tokens need a token-preserving parse boundary

### 2.1 Relevant v0.2 requirements

The current specification establishes all of the following:

- The input is JSON, and parser failures are classified as `INVALID_INPUT`.
- `degree_bound` must lexically match `0|[1-9][0-9]*`.
- A value above `MAX_DEGREE_BOUND=16` is a deterministic `RESOURCE_LIMIT`.
- Oversized integer literals must be detected by length before conversion.
- The check order places JSON parsing/structure before degree-bound classification.

These requirements can coexist, but only if “JSON parsing” is not implemented as an eager conversion of every numeric token into a bounded machine integer or a runtime-limited big integer.

### 2.2 Concrete differential risk

Consider a valid JSON document whose `degree_bound` token consists of thousands of decimal digits and otherwise has valid structure.

A JSON implementation that converts the token immediately may:
- accept it as an arbitrary-precision integer;
- reject it due to a runtime digit-conversion ceiling;
- convert it to floating point or another lossy representation;
- preserve its lexical token for later validation.

Only the last behavior (or an equivalent token-aware preflight) makes the normative distinction reliable without changing the contract. If a runtime raises a conversion exception, the result must not automatically become `INVALID_INPUT` when the raw token is a valid nonnegative JSON integer above the configured maximum.

### 2.3 Required v0.3 clarification

Define a staged parser interface:

1. Enforce `MAX_INPUT_BYTES` on raw bytes.
2. Validate UTF-8/BOM and JSON lexical/syntactic structure without converting the `degree_bound` token to a numeric value.
3. Preserve the exact source span or digit string for the `degree_bound` token.
4. Validate that token against the ASCII integer grammar.
5. Compare its canonical decimal magnitude with `MAX_DEGREE_BOUND` using a bounded lexical comparison (or a conversion whose cost is already bounded by the input-byte cap).
6. Only after proving it is within the configured bound, convert it to the internal integer type.
7. Continue with the remaining structural and row/rational checks in the explicitly specified precedence.

This is a candidate parsing architecture, not a requirement to write a custom JSON parser. A decoder with token-preserving hooks may suffice. The contract must state whether structural JSON errors take precedence over a valid-but-oversized degree token when both are present in one document.

### 2.4 Boundary fixtures required

At minimum, freeze raw-byte fixtures for:
- `degree_bound: 16` → accepted boundary;
- `degree_bound: 17` → `RESOURCE_LIMIT`;
- a valid integer token with thousands of digits → `RESOURCE_LIMIT`, without eager conversion;
- `degree_bound: 017` → `INVALID_INPUT` (invalid JSON number token);
- `degree_bound: 3.0`, `3e0`, `-0`, `+3` → `INVALID_INPUT`;
- malformed JSON elsewhere plus an oversized but otherwise valid degree token → expected precedence explicitly frozen;
- valid JSON with duplicate `degree_bound` keys → `INVALID_INPUT`, without parser-dependent first/last-key behavior.

The existing v0.2 rule that parser failures are invalid input should be refined to distinguish a genuine JSON syntax/encoding failure from an implementation failure while converting a token that the contract says must be classified by its lexical form.

## 3. Finding B — semantic certificate acceptance requires output-side resource validation

### 3.1 The interaction

PR #18 recommends:
- deterministic output from each producer;
- semantic verifier acceptance of any certificate satisfying the schema;
- no requirement for cross-implementation byte-identical witnesses.

This is a sensible separation between reproducibility and mathematical validity. But it has an important consequence: the verifier cannot validate resource limits using only the original input bytes.

The size of a supplied certificate is a property of the proposed output bytes. Two semantically valid certificates for the same input can have different coefficient sizes and serialized lengths.

### 3.2 Concrete example class

For `INSUFFICIENT_DATA`, the input may admit infinitely many degree-bounded polynomials. Therefore there can be many valid `TWO_SOLUTIONS` certificates, including pairs with much larger rational coefficients than the simple canonical construction (interpolant plus product of x-differences).

The determinant bounds in PR #16 bound the specified construction. They do not bound every mathematically valid pair of polynomials that could be supplied as a semantic certificate.

Thus:
- PR #16's construction-specific output bounds remain useful;
- those bounds must not be generalized to arbitrary accepted certificates;
- the verifier must enforce `MAX_OUTPUT_BITS` on the actual output coefficients it parses;
- serialization/output byte limits, if introduced, must also be checked against the actual output bytes.

### 3.3 Required verifier sequence

The normative contract should define a safe output-validation sequence:

1. Apply an explicit maximum output-byte limit before parsing output, if the system has one.
2. Parse output with the same token-preserving and strictness principles as input.
3. Validate output structure and status-specific schema.
4. Check the bit length of every rational numerator and denominator actually present in the output, including certificate vectors.
5. Apply the documented status/precedence rule for output-limit violations.
6. Only then perform potentially expensive semantic certificate checks, within the declared operational budget.

The current v0.2 specifies `MAX_OUTPUT_BITS` for written polynomial or `TWO_SOLUTIONS` coefficients, but does not define a separate output-byte cap. A v0.3 should state whether one exists and how output parsing is bounded.

### 3.4 Status semantics need precision

A solver that cannot emit a result because its required output exceeds a deterministic output limit may report `RESOURCE_LIMIT`. A solver that emits an oversized certificate despite the limit has violated the output contract; the verifier should reject that output. The specification must distinguish these two situations so that “oversized output” is not ambiguously treated as an accepted mathematical result.

A process crash, memory kill, or serialization failure remains an outer operational outcome, not proof of a mathematical status.

## 4. Audit of PR #16 arithmetic bounds

The following checks were performed by re-deriving the displayed inequalities in the PR #16 document. This is an internal mathematical audit, not an independent external review and not a machine-checked formal proof.

### 4.1 Determinant/Cramer bound

For (s\le17), each cleared integer matrix entry is a product of (s) factors, each with magnitude below (2^{100}), so each entry has magnitude below (2^{100s}). The determinant expansion has (s!) terms, each with magnitude below (2^{100s^2}). Thus:

[
|\det M|<s!\,2^{100s^2}.
]

The same entry bound applies when a column is replaced by the cleared right-hand side. Reducing a Cramer quotient cannot increase the absolute numerator or denominator relative to the unreduced determinant pair. With (lceil\log_2(17!)\rceil=49), the stated 28,949-bit bound is conservative and the derivation is sound under the stated input assumptions.

### 4.2 TWO_SOLUTIONS construction bound

For (m\le16), the interpolant coefficient bound (K_m\le25,645) follows from the determinant bound. For (Q(X)=\prod(X-x_i)), using the common denominator (prod b_i), the denominator is below (2^{1600}), and each numerator coefficient is a sum of at most (2^{16}) terms, each below (2^{1600}), hence below (2^{1616}).

For adding (p+Q), the two numerator cross-products are bounded respectively by (2^{27,245}) and (2^{27,261}); their sum is below (2^{27,262}). The denominator is below (2^{27,245}). The stated 27,262-bit bound is conservative.

### 4.3 Newton temporary bound

With reduced divided-difference operands bounded by (K=28,949), subtraction creates raw numerator below (2^{2K+1}) and denominator below (2^{2K}). An input-node difference has numerator below (2^{201}) and denominator below (2^{200}). Dividing by that difference yields raw numerator and denominator below (2^{2K+201}=2^{58,099}), so the stated “below 58,100 bits” bound is conservative.

### 4.4 Newton basis and product bounds

The elementary-symmetric coefficient expansion has at most (2^k) terms over a common denominator below (2^{100k}), giving numerator below (2^{101k}). At (k=16), the bounds are 1,616 and 1,600 bits. Multiplying by a divided difference bounded by 28,949 bits gives the stated 30,565-bit coarse product bound.

### 4.5 Naive sum bound

Putting 17 rational terms over the product of their denominators gives a denominator below (2^{17\cdot30,565}=2^{519,605}). The numerator is bounded by 17 times this magnitude, hence below (2^{519,610}). The corrected 519,610-bit estimate is conservative for the deliberately naive accumulation described.

### 4.6 Horner bound

If each final coefficient component is below (2^K) and each input x component below (2^{100}), one Horner step increases the uniform component bound by at most (K+101) bits. Starting from (K=28,949) and performing at most 16 steps gives:

[
17K+16\cdot101=493,749.
]

The arithmetic is consistent with the stated recurrence.

### 4.7 Scope limitation

These checks validate the displayed inequalities under the stated assumptions; they do not establish:
- that a production implementation follows the exact operation order;
- a total memory bound or wall-clock bound;
- safety of every rational library or serialization routine;
- correctness of PR #16 certificate semantics;
- a formal proof checked by a proof assistant.

No correction to the numerical inequalities above was found in this audit. The claims remain conditional and should still receive an independent mathematical review before being used as normative limits.

## 5. Consequences for PR #18

PR #18's three recommendations remain reasonable, with two clarifications required:

1. **Input classification is not exclusively a function of converted input objects.** The verifier needs original bytes and lexical token information to classify malformed versus oversized values deterministically.
2. **Resource classification is not exclusively a function of input bytes.** Output-side limits depend on the actual proposed output bytes and certificate contents.

The phrase “the solver and verifier independently classify deterministic input/resource limits from the original bytes” should therefore be expanded to cover:
- input limits from original input bytes and configuration;
- output limits from proposed output bytes and configuration;
- process-level interruptions from the outer runner.

## 6. Recommended follow-up

Before v0.3:
- clarify token-preserving degree-bound parsing and precedence;
- define strict output parsing and whether an output-byte cap exists;
- require verifier enforcement of `MAX_OUTPUT_BITS` on actual certificate coefficients;
- preserve the distinction between construction-specific coefficient bounds and arbitrary semantic witness bounds;
- freeze the boundary fixtures listed above;
- add output-size and parser-precedence mutations to the verifier suite.

No v0.2 edits or implementation should be made until the owner reviews and accepts the resulting specification changes.

## 7. Explicit non-claims

- This is an internal coordinator audit, not an external independent review.
- No second AI or human reviewer participated.
- No code, parser, solver, verifier, or test suite was implemented or executed.
- The arithmetic was re-derived from the displayed inequalities, not formally machine-checked.
- No owner decision is assumed.
- PR #16, PR #17, and PR #18 are not merged by this note.
- The implementation gate remains CLOSED.
