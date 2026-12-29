# Oracle assurance and evidence gates for Phase Zero

- Date: 2026-12-29
- Base: `main` at `efb3542e2fd33b5f2dcd3b17eddc19f40f999171`
- Normative specification examined: `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md`, v0.2
- Related research: PR #17 (verification/test strategy), PR #18 (verifier contract), PR #19 (parser/output limits)
- Status: coordinator proposal; not accepted policy
- Implementation status: no oracle, verifier, solver, harness, or tests implemented

## 1. Executive finding

The v0.2 evaluation protocol names an exact rational linear-system solver as the reference for cases whose expected classification cannot be inferred directly from the hidden generating polynomial. However, it does not specify how that reference solver is itself checked.

This creates an assurance gap: a faulty oracle can label a correct solver wrong, or a faulty oracle and candidate generator can agree on an incorrect expected result. A second implementation is useful only to the extent that it has meaningfully different failure modes and its result is independently checkable.

The proposed remedy is not to declare one component “the truth.” It is to separate three roles:

1. **Candidate generator:** proposes a mathematical result and a witness/certificate.
2. **Verifier:** checks the supplied result directly against the original input and the mathematical contract.
3. **Evaluation oracle(s):** independently classify generated test cases and compare candidate behavior; they are evidence for testing, not the authority that verifies an individual output.

Where possible, mathematical certificates should make the verifier independent of a reference solver's classification.

## 2. What can be verified without trusting a reference solver

For the bounded polynomial problem, each mathematical status has a compact exact justification.

### 2.1 RECOVERED

A verifier can establish:
- the supplied coefficient vector is canonical and has degree at most d;
- exact evaluation matches every input observation;
- at least d+1 distinct x-values exist.

The uniqueness theorem then establishes that this polynomial is the only member of P_d fitting the observations.

No reconstruction oracle is needed to verify the returned polynomial. The verifier does not need to reproduce the candidate generator's interpolation process.

### 2.2 INSUFFICIENT_DATA

The verifier can establish:
- repeated x-values have no conflicting y-values;
- the number m of distinct x-values is less than d+1;
- two supplied, distinct polynomials of degree at most d both fit every observation.

These facts establish existence of at least two solutions and hence non-uniqueness. Again, a reference solver is not required to validate the certificate.

### 2.3 INCONSISTENT_DATA

There are two certificate forms:
- **CONFLICT:** two original rows have equal x and unequal y.
- **DEGREE_VIOLATION:** d+2 original rows have distinct x-values and a nonzero exact divided difference of order d+1.

Either certificate establishes that no polynomial of degree at most d fits all observations. The verifier checks the witness directly.

### 2.4 Why evaluation still needs an oracle

Certificate verification establishes that an individual claim is sound. It does not establish that the candidate generator classifies every input correctly or always finds a certificate when one exists.

Evaluation therefore still needs independent expected outcomes, especially to measure false rejections, missed cases, and completeness over the bounded test suite. This is the separate job of the oracle layer.

## 3. Proposed oracle architecture

Use at least two independently written exact reference routes for the generated evaluation corpus. The precise implementation language and libraries remain an engineering decision; the following is a design target, not a selected stack.

### Oracle A — exact rational linear algebra

- Construct the augmented Vandermonde system over Q using all distinct observations and columns 0 through d.
- Determine consistency and rank exactly.
- For a consistent system, determine whether the solution is unique.
- Return a coefficient vector when unique, and exact rank/solution-space evidence where useful.
- Do not import solver, verifier, interpolation, or rational-normalization code.

### Oracle B — interpolation plus exact residual checks

- For m >= d+1, construct the candidate from d+1 distinct points using an independently written exact interpolation route.
- Evaluate the candidate at every remaining distinct point using exact arithmetic.
- For m < d+1, independently establish consistency of repeated x-values and use the explicit family of solutions/certificate construction.
- Keep this implementation separate from Oracle A and from production reconstruction.

Oracle B is algorithmically different from Gaussian elimination in its interpolation/evaluation structure, but it is not perfectly independent: both rely on the same mathematical uniqueness theorem and may share integer arithmetic/runtime dependencies. Record those common assumptions.

### Witness checker — independent third role

A small checker validates the mathematical evidence emitted by either oracle:
- a coefficient vector is within the degree bound and fits all rows;
- a claimed inconsistent system has a valid conflict or degree-violation witness;
- rank/solution-space claims are consistent with the dimensions and exact equations.

The witness checker should not call either oracle's solve/classify routine. Its job is to verify supplied evidence, not to search for a solution.

If Oracle A and Oracle B disagree, do not resolve the disagreement by majority vote or by trusting the more mature implementation. Mark the case unresolved, preserve the raw artifact, minimize it, and investigate before using it as an expected-result fixture.

## 4. Oracle independence is a fault model, not a file count

For each component, record:
- source repository and commit;
- language, runtime, compiler/interpreter version;
- exact-arithmetic and JSON libraries;
- shared dependencies and copied code;
- algorithmic formulation;
- test fixtures and their provenance;
- whether the component was written before or after candidate implementation behavior was observed.

A different file, module, class, package, or process does not establish independence. A different language also does not guarantee independence if the same algorithm and assumptions are copied.

At minimum:
- neither oracle imports candidate-generator or verifier code;
- the verifier imports neither oracle;
- oracle arithmetic helpers are not reused by the candidate generator;
- shared big-integer/runtime dependencies are explicitly listed;
- hand-derived fixtures are not generated from the same oracle implementation they are intended to test.

Absolute independence is not attainable. The goal is to expose and reduce common-mode failures, not to claim their elimination.

## 5. Frozen-suite provenance and expected-result rules

Each fixture should identify its expected result provenance:

| Provenance | Permitted use | Required evidence |
|---|---|---|
| Hand-derived | Core deterministic suite | Human-checkable derivation and independent review |
| Certificate-derived | Status verification | Raw input plus exact witness independently checked |
| Dual-oracle agreement | Generated differential suite | Oracle A and B outputs, versions, seeds, and agreement |
| Minimized failure | Regression suite | Original failing artifact, minimizer record, preserved raw case |
| Boundary/contract | Parser and resource suite | Exact raw bytes, configured limits, normative precedence |

Rules:
1. Never silently replace an expected result after an implementation fails.
2. An oracle disagreement is not a fixture with a guessed expected value.
3. A hidden generating polynomial is provenance, not automatically the expected classification; the observed finite dataset and degree bound determine the mathematical result.
4. Preserve exact raw input and output bytes, not only parsed objects.
5. Separate generator secrets from files visible to the candidate generator.
6. A change to expected behavior requires a new fixture-suite version and a reviewed rationale.

## 6. Acceptance gates for the oracle and verifier

These are proposed measurable gates for Phase Zero; they are not yet accepted project policy.

### Gate O1 — oracle separation
- Two exact reference routes are independently implemented.
- Neither imports candidate-generator or verifier logic.
- Dependencies and common-mode assumptions are recorded.
- The witness checker imports neither oracle's solve/classify implementation.

### Gate O2 — oracle agreement and evidence
- All frozen generated cases have matching Oracle A and Oracle B classifications.
- For unique cases, coefficient vectors agree exactly.
- For each mathematical status, a certificate or hand-derived rationale is available for the core fixtures.
- Every disagreement is resolved and documented before the case becomes normative test data.
- Oracle outputs and raw artifacts are reproducible from recorded commits, versions, seeds, and commands.

### Gate V1 — verifier soundness on the frozen corpus
- Every valid result/certificate in the mandatory corpus is accepted.
- Every invalid mutation in the mandatory corpus is rejected.
- A valid but noncanonical semantic certificate is accepted if the owner adopts semantic certificate acceptance.
- The verifier checks raw input and actual output bytes, including status-specific schemas and output limits.
- Verifier failure is never translated into the opposite mathematical conclusion.

### Gate V2 — independence
- The verifier imports no candidate-generation or oracle solve/classify code.
- Its parsing, rational validation, normalization, and certificate checking boundaries are explicit.
- Shared dependencies are recorded in a trusted-computing-base list.
- Tests demonstrate rejection of representative common-mode defects, not merely successful agreement on normal cases.

### Gate T1 — test harness integrity
- The harness preserves raw artifacts and does not rewrite expected results automatically.
- Hidden generator state is unavailable to the candidate generator and verifier.
- Seeds, versions, configuration, and environment are recorded.
- A deliberately faulty oracle or harness mutation is detected by independent fixture/witness checks.
- Failed, skipped, timed-out, and unresolved cases remain visible in reports.

### Gate T2 — mutation evidence
- Mutations cover candidate generator, verifier, oracle, parser, and harness separately.
- Each mutant has an explicit expected detection mechanism and test.
- Report total mutants, killed mutants, surviving mutants, equivalent/unreachable mutants, and exclusions with rationale.
- Do not use an arbitrary mutation-score percentage as a substitute for reviewing survivors.
- Include both false-acceptance and false-rejection tests: reject invalid certificates and accept valid alternative certificates where semantic acceptance is the contract.

### Gate P1 — bounded claims
A passing report must state the exact domain covered: v0.2 input limits, rational grammar, degree range, row count, fixture suite version, seeds, implementations, and environments. It must not claim correctness for all possible inputs, general scientific discovery, or broader SPLY goals.

## 7. Important distinction: soundness versus completeness

The evidence report should keep these separate:

- **Verifier soundness evidence:** invalid candidate claims/certificates are rejected in the tested corpus; valid claims are accepted.
- **Candidate completeness evidence:** the generator finds the correct status and witness for every in-scope test case.
- **Oracle reliability evidence:** independent reference routes and witness checks agree on expected outcomes.
- **Harness reliability evidence:** the process does not leak hidden data, corrupt artifacts, or silently alter expectations.

A candidate generator may be sound on every result it emits but incomplete because it returns an operational failure on valid inputs. Conversely, a generator may classify every fixture but emit certificates the verifier cannot validate. One metric must not conceal the other.

## 8. Open decisions before v0.3

1. Whether two exact oracle routes are mandatory for all generated cases or only for the frozen acceptance corpus.
2. Which algorithmic formulations and runtimes will implement Oracle A and Oracle B.
3. Whether a third witness checker is required as a separate executable or may be a small separately reviewed test component.
4. Which certificate semantics and canonicality rules the owner adopts.
5. Which output-byte and output-bit limits the normative contract will impose.
6. Which mutation families are mandatory at Phase Zero exit.
7. Where immutable fixture manifests and raw artifacts will be stored.

## 9. Explicit non-claims

- No oracle, witness checker, solver, verifier, harness, or tests were implemented or executed.
- No independent human or external model review is claimed.
- The proposed architecture does not eliminate shared mathematical assumptions or runtime dependencies.
- Agreement between two oracles is not a proof of correctness.
- Passing the proposed gates is bounded evidence, not a proof over all inputs.
- v0.2 is unchanged and not accepted by this note.
- No implementation is authorized by this note.
