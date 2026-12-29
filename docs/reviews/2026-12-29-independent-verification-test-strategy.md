# Independent verification and adversarial test strategy

- Date: 2026-12-29
- Base: `main` at `efb3542e2fd33b5f2dcd3b17eddc19f40f999171`
- Normative input under study: `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md`, v0.2
- Status: research proposal; not accepted policy
- Implementation status: no solver, verifier, parser, test runner, or fixture corpus implemented by this document

## 1. Purpose

This note defines how Phase Zero should test the claim that a result is correct without allowing the candidate generator to be its own authority.

The key threat is common-mode failure: two components agree because they share the same incorrect assumption, parser, arithmetic helper, certificate interpretation, or copied implementation. Agreement is evidence only to the extent that the failure modes are meaningfully independent.

This is a test architecture proposal, not a claim that SPLY currently has an independent verifier.

## 2. Trust model and component boundaries

Treat the following as distinct roles, even if initially they run in one process:

1. **Raw-input recorder** — preserves the exact input bytes and the declared configuration.
2. **Parser A** — parses input for the solver.
3. **Candidate generator** — classifies and constructs a candidate/certificate.
4. **Parser B** — independently parses the same original bytes for verification.
5. **Verifier** — checks the proposed result from raw input and does not import or call candidate-generation code.
6. **Reference oracle** — used only by the test harness to calculate expected outcomes; never available to the solver.
7. **Test harness** — generates cases, applies mutations, compares outcomes, and records artifacts.

For Phase Zero, Parser B and the verifier should not import Parser A, the solver's rational parser, normalization, reconstruction, or certificate-generation helpers. If both parsers use the same third-party JSON decoder, that decoder remains a shared trusted dependency and must be recorded as such. A separate source file or package is not, by itself, independence.

### 2.1 Fault model

The test plan should explicitly target these fault classes:

- **Lexical/parser faults:** malformed UTF-8, BOM, trailing bytes, duplicate keys, numeric token coercion, non-ASCII digits, escaped strings, oversized tokens.
- **Rational representation faults:** sign handling, zero, gcd, denominator positivity, canonical form, integer overflow or truncation.
- **Mathematical faults:** wrong interpolation, wrong degree, repeated-x grouping, order dependence, incorrect exact evaluation.
- **Certificate faults:** wrong row indices, wrong row order, false conflict, invalid pair of solutions, zero rather than nonzero divided difference.
- **Contract faults:** missing/extra fields, wrong status, incorrect counts, warnings, limits, or metadata.
- **Resource faults:** limit checked too late, wrong precedence, unbounded allocation, arithmetic temporary growth, timeout misclassified as a mathematical result.
- **Common-mode faults:** same algorithm, helper, copied code, parser, normalization routine, or test oracle reused by two supposedly independent roles.

The verifier is not expected to detect a defect in every shared primitive. The trusted computing base must be named; it cannot be made empty.

## 3. Oracle hierarchy

No single oracle should be treated as infallible. Use several kinds of evidence with different failure modes.

| Oracle/evidence | What it can establish | Main limitation |
|---|---|---|
| Hand-derived fixtures | Known exact outcomes for small cases | Limited scale; human transcription errors |
| Exact linear-system oracle | Exact solution/status for arbitrary small rational cases | Its implementation may be wrong |
| Exact Lagrange implementation | Independent reconstruction route | Shares rational arithmetic/runtime risks |
| Exact Newton implementation | Differential reconstruction route | Still shares mathematical assumptions and possibly libraries |
| Semantic certificate checker | Whether the supplied certificate proves its stated property | Does not prove the generator chose a canonical certificate |
| Metamorphic properties | Invariants under controlled transformations | A shared bug can preserve the same wrong invariant |
| Mutation testing | Whether tests detect known classes of defects | Cannot prove absence of unknown defects |
| Independent human review | Challenges assumptions and derivations | Review quality and scope are limited |

The exact linear-system oracle must be implemented separately from the production reconstruction path. Prefer a different algorithmic formulation and separately written rational operations. Record any shared big-integer or JSON runtime dependencies.

For small degrees, a third exact method can enumerate/check the defining linear constraints using rational Gaussian elimination. The oracle should output an independently checkable witness: coefficient vector for a solution, or a nonzero inconsistency witness / exact rank result for no solution. Do not rely on a second copy of the production code as the reference.

## 4. What the verifier must decide independently

The verifier receives:
- the original raw input bytes;
- the explicit limits/configuration;
- the proposed serialized output bytes.

It independently parses and validates the input, then checks every output field. It must not accept the solver's parsed object as authoritative.

### 4.1 Mathematical results

- `RECOVERED`: validate canonical coefficient encoding; degree; exact evaluation against every original row; distinct-x count; selected-row rules; redundant-point count; warning rules; claims; and all required metadata.
- `INSUFFICIENT_DATA`: independently establish consistent repeated-x groups and fewer than d+1 distinct x-values; check two canonical, distinct polynomials of degree at most d; evaluate both on every distinct observation.
- `CONFLICT`: independently validate row indices, exact equality of x, and inequality of y. If canonical certificate selection is required, independently enforce the selection rule too.
- `DEGREE_VIOLATION`: validate exactly d+2 distinct-x rows in the required order and independently compute a nonzero order-(d+1) divided difference, or use an independently implemented exact rank test. Confirm that the rows are drawn from the original input and that the certificate's ordering contract is met.

### 4.2 Non-mathematical results

The verifier/test harness must independently distinguish:
- `INVALID_INPUT` and its exact reason category;
- `RESOURCE_LIMIT` and the specific first limit reached under the specified precedence;
- `INTERNAL_ERROR` / `VERIFICATION_FAILED`, which must never be reinterpreted as a mathematical conclusion.

A test-only checker that merely validates successful mathematical results leaves a major gap: malformed inputs and resource-limit misclassification can still produce false claims.

## 5. Frozen suite design

The first frozen suite should be small enough to audit by hand, but cover every contract boundary. Each fixture is immutable after acceptance. A fixture change creates a new version; it must not silently rewrite historical expected results.

### 5.1 Fixture record

Each case should be stored with:
- stable case ID;
- exact raw input bytes (not only a parsed object);
- exact configuration and limits;
- expected status and reason;
- expected mathematical witness or certificate constraints;
- exact expected output only where byte-level canonicality is part of the contract;
- independent rationale/reference calculation;
- provenance: hand-derived, generated, minimized from a failure, or boundary test;
- suite version and SHA-256 digest.

Do not store only the hidden polynomial. The solver must receive only raw input and configuration. Keep generator secrets and oracle metadata in a separate evaluation artifact.

### 5.2 Mandatory fixture families

| Family | Minimum cases |
|---|---|
| Base mathematics | zero polynomial; nonzero constant; degree 1; degree 16; sparse polynomial; negative and fractional coefficients |
| Information boundary | m=0; m=d; m=d+1; m=d+2; d=0 with empty and one-point inputs |
| Repeated x | repeated identical rows; repeated x with conflicting y; multiple conflict groups |
| Degree boundary | hidden degree below d; equal to d; above d with d+1 points; above d with d+2 or more points |
| Known ambiguity | x^3-x at -1, 0, 1 with d=1; expected RECOVERED zero polynomial and warning, not INCONSISTENT_DATA |
| Ordering | permutations of the same consistent and inconsistent datasets |
| Rational grammar | every accepted and rejected example in §3.1, including escaped JSON strings and non-ASCII digits |
| JSON structure | duplicate/unknown/missing keys; wrong shapes/types; NaN/Infinity; BOM; trailing content |
| Limits | exactly at each limit and one unit above; precedence when multiple limits are exceeded |
| Output contract | zero polynomial encoding; trailing-zero rejection; wrong coefficient order; extra/missing fields |
| Certificates | valid certificates; each certificate mutated one field at a time; false, malformed, and noncanonical certificates |
| Operational | simulated timeout, memory cap, arithmetic exception, serialization failure; none may become a mathematical status |

The hand-derived core should include at least one case per status and one fixture for every edge condition that changes a branch in the specification. The exact count should be chosen only after the case list is reviewed.

## 6. Mutation testing

Mutation testing asks whether the suite rejects deliberately defective outputs and implementations. A test suite that passes only the correct implementation once is weak evidence.

### 6.1 Output mutations

For each valid output, create mutations including:
- change one coefficient by a nonzero rational amount;
- swap two coefficients;
- append a trailing zero;
- change the degree or coefficient order;
- change one selected row index;
- alter row/distinct-x/redundant counts;
- remove or add a required field;
- insert an unknown field;
- alter one limit or warning;
- change status while leaving the old payload;
- change one rational to a noncanonical but numerically equal spelling.

Every mutation expected to violate the contract must be rejected by the verifier.

### 6.2 Certificate mutations

- CONFLICT: out-of-range index; same row twice; different x; same y; reversed pair if order is canonical.
- TWO_SOLUTIONS: identical polynomials; degree above d; one polynomial fails one row; malformed rational; noncanonical vector; wrong zero representation.
- DEGREE_VIOLATION: fewer/more than d+2 rows; repeated x; row not in input; wrong order; zero divided difference; altered index producing a valid-looking but unrelated subset.

The verifier must reject each invalid certificate for the right semantic reason. If canonicality is not required, a different but valid certificate must be accepted; do not accidentally test a stronger contract than the owner approved.

### 6.3 Implementation mutants

Introduce one defect at a time in isolated test builds:
- compare rationals lexically rather than numerically;
- treat equal x-values as distinct;
- skip one redundant observation;
- use floating-point arithmetic for one operation;
- use the wrong interpolation degree;
- reverse coefficient order;
- use a non-exact division;
- accept a malformed rational;
- check a resource limit after integer conversion/allocation;
- trust solver-supplied counts or selected rows;
- share the solver's parser/normalizer in the verifier;
- treat verifier failure as proof of inconsistency.

A mutant is “killed” only when a test reliably fails for the expected reason. Record surviving mutants; do not hide them by excluding inconvenient cases.

## 7. Metamorphic and differential properties

Use transformations with mathematically justified expected behavior:

1. **Permutation:** permuting input rows preserves the mathematical status and recovered polynomial, provided the transformed serialization remains within input limits. Selected rows/certificates may change only as allowed by the contract.
2. **Duplicate insertion:** adding a duplicate identical observation preserves the mathematical result when the new row remains within MAX_ROWS and MAX_INPUT_BYTES; row_count changes, distinct_x_count does not.
3. **Consistent affine change of y:** replacing every y by alpha*y+beta with rational alpha !=0 changes the polynomial accordingly and preserves consistency/status, provided all transformed rationals remain canonical and within input/output limits.
4. **Invertible affine change of x:** x' = u*x+v with rational u !=0 transforms the polynomial by substitution and preserves degree/status, provided all transformed rationals remain canonical and within limits.
5. **Scaling representation:** equivalent rational values represented in noncanonical syntax must be rejected if v0.2's canonical-input rule is retained; mathematical equivalence must not bypass lexical contract.
6. **Redundant point addition:** adding a point that exactly matches the candidate preserves RECOVERED and increments the redundant-point count.
7. **Single-point corruption:** with m>=d+2, changing one distinct y so it no longer lies on the unique candidate should produce INCONSISTENT_DATA; choose fixtures whose non-membership is independently established.
8. **Certificate substitution:** any semantically valid certificate should pass if the contract permits noncanonical certificates; invalid substitutions must fail.

Run each property with deterministic seeds and also with fresh seeds recorded in the report. Metamorphic success is supplementary; it does not replace exact oracle comparison.

## 8. Resource and parser adversarial testing

Test the *order* of checks, not just individual limits. For every limit L:
- exact boundary L;
- first value above L;
- malformed value whose length also exceeds L;
- input violating two limits simultaneously;
- very long valid lexical token that must be rejected before unsafe integer conversion;
- deeply nested or oversized JSON;
- serialization of output rationals near the output-bit boundary.

Record whether a limit is checked before allocation, conversion, or expensive arithmetic. The v0.2 parser contract specifies precedence; tests must encode that exact order.

A process-level timeout or memory kill is not a solver status unless the outer runner maps it to a documented operational result. The runner must preserve raw logs and never convert an interrupted run into `INCONSISTENT_DATA`.

## 9. Reproducibility and immutable evidence

Each run report should include:
- suite version and suite digest;
- generator version and seed;
- solver, verifier, and oracle commit IDs;
- runtime/compiler and dependency versions;
- operating system and architecture;
- exact command and configuration;
- raw input/output artifacts;
- per-case status and verifier result;
- wall-clock and memory measurement method;
- all failures, crashes, timeouts, and skipped cases.

A frozen suite should be append-only by version. Never edit expected outputs to make a new implementation pass without a reviewed explanation. A minimized failing case becomes a new fixture with its own provenance; preserve the original failing artifact.

For every release candidate, run:
1. frozen hand-derived suite;
2. frozen adversarial/mutation suite;
3. deterministic property suite;
4. differential exact-oracle suite;
5. resource-boundary suite;
6. verifier-only suite with fabricated outputs and certificates.

## 10. Acceptance gates proposed for implementation authorization

These are proposals, not accepted policy:

- Every mathematical fixture has a hand-checkable rationale or an independently generated exact witness.
- The oracle does not import solver or verifier code.
- The verifier does not import solver or oracle code.
- Parser independence and all shared trusted dependencies are explicitly recorded.
- Every output mutation in the mandatory matrix is rejected when invalid.
- Every valid certificate form permitted by the contract is accepted.
- All frozen in-scope cases produce exact expected classifications and coefficient vectors.
- No false successful mathematical result appears in the frozen or recorded property/differential suites.
- No timeout, crash, or resource-limit outcome is reported as a mathematical conclusion.
- Every test run is reproducible from recorded artifacts and versions.
- Surviving implementation mutants are documented and justified; no arbitrary mutation-score percentage substitutes for analysis.

Passing this gate is evidence about the bounded Phase Zero problem only. It does not establish correctness for other mathematical domains or general discovery.

## 11. Open decisions

Before implementation, the owner/reviewers must settle:

1. Whether verifier input parsing must be a separate implementation or whether a shared JSON decoder is an explicitly accepted trusted dependency.
2. Whether certificates are semantic witnesses (any valid one accepted) or canonical outputs (one exact selection required).
3. Whether the verifier independently classifies invalid/resource-limited input or whether an external trusted front-end owns those statuses.
4. Which exact linear-system oracle implementation and language/runtime will be used.
5. Which mutation families are mandatory for the first frozen suite.
6. Whether suite manifests and raw artifacts are committed to the repository or stored as immutable release artifacts with hashes.

## 12. Explicit non-claims

- No test suite, test runner, solver, parser, verifier, or oracle has been implemented by this document.
- No test has been executed.
- No independent review is claimed.
- Passing proposed tests would not prove correctness for all possible inputs.
- A zero observed false-success count is not a proof of zero possible false successes.
- The specification v0.2 is not changed or accepted by this document.
- The implementation gate remains CLOSED.

## 13. Requested review

Review the fault model, oracle separation, verifier responsibilities, frozen-suite schema, mutation catalogue, metamorphic properties, and proposed gates. In particular, identify any path by which solver and verifier could agree on a wrong result because they share a parser, representation, algorithm, test oracle, or unexamined assumption. Do not edit v0.2 or implement production code.
