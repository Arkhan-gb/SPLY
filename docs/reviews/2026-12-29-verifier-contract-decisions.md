# Verifier contract decisions: parser independence, certificates, and status ownership

- Date: 2026-12-29
- Base: `main` at the commit inspected before this branch was created
- Normative input: `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md`, v0.2
- Related research: PR #16 (certificate/verifier/bit bounds); PR #17 (independent verification strategy)
- Status: coordinator research proposal; not accepted policy
- Scope: resolve three interface questions sufficiently to prepare a later v0.3 review
- Implementation status: no production parser, solver, verifier, or test suite is implemented by this note

## 1. Executive recommendation

The three open questions should be resolved as follows, subject to owner review:

1. **Input parsing:** the verifier must independently validate the original raw input bytes and must not consume the solver's parsed object. For the first experiment, a separately implemented strict input-validation path is preferred. Sharing a low-level JSON library may be permitted only as an explicitly recorded trusted dependency; rational grammar validation, duplicate-key rejection, degree-bound lexical validation, and resource checks must not be shared solver helpers. A second language/runtime is a stronger optional assurance tier, not a prerequisite.
2. **Certificates:** require deterministic output from each conforming producer, but make verifier acceptance semantic. The verifier accepts any certificate that proves the claimed status and satisfies the normative schema. Cross-implementation byte-identical certificates are not required unless a later interoperability requirement justifies that cost.
3. **Invalid/resource statuses:** the solver and verifier each classify raw input independently under the same normative precedence. A verifier must not trust a solver-supplied `INVALID_INPUT` or `RESOURCE_LIMIT` result. Process-level timeout, memory kill, crash, or infrastructure failure belongs to an outer runner and must never be re-labelled as a mathematical status.

These are recommendations, not decisions. They do not authorize editing v0.2 or beginning implementation.

## 2. Contract conflict found between v0.2 and PR #17

The current v0.2 §8 says a shared rational parser is allowed if documented and tested separately. PR #17 proposes Parser B as an independent implementation and says it must not import Parser A, the solver's rational parser, normalization, reconstruction, or certificate-generation helpers. PR #17 also acknowledges that a shared third-party JSON decoder remains a common trusted dependency.

These statements are not necessarily logically incompatible, but the boundary is underspecified:

- Does “shared rational parser” mean sharing the complete lexical grammar and conversion routine, or only a low-level integer/rational primitive?
- Does Parser B independently establish the original JSON structure, duplicate-key behavior, token spelling, and UTF-8 validity?
- Can the verifier distinguish a syntactically valid oversized integer token from a parser runtime exception?
- Which exact component owns the first-failure precedence?

A v0.3 contract must replace the vague phrase “shared parser” with an explicit dependency boundary and a testable list of independently checked properties.

## 3. Decision A — parsing and trusted dependencies

### 3.1 Threat model

The verifier is intended to catch false or malformed solver outputs. If both components interpret the same raw bytes incorrectly, agreement is not meaningful. Relevant common-mode cases include:

- duplicate JSON keys silently resolved by “first wins” in one parser and “last wins” in another;
- a JSON integer token converted to a floating-point number or truncated;
- a long integer rejected by a runtime conversion limit before SPLY can classify it;
- Unicode digits accepted by a broad digit predicate despite the ASCII-only grammar;
- escaped JSON strings decoded differently or validated before rather than after JSON unescaping;
- trailing bytes, BOM, invalid UTF-8, or non-standard NaN/Infinity tokens accepted inconsistently;
- negative zero, exponent notation, decimal notation, or leading zeros accepted as a degree bound;
- rational grammar, gcd, sign, or denominator normalization shared between solver and verifier.

### 3.2 Recommended boundary

The verifier must receive the exact original input byte sequence and independently determine:

1. whether the bytes are valid UTF-8 under the contract;
2. whether a BOM or trailing non-whitespace content is present;
3. whether the document is exactly one JSON object with the required keys;
4. whether duplicate keys, unknown keys, and missing keys are rejected;
5. whether `degree_bound` has an allowed lexical integer token, before converting it to a machine integer;
6. whether observation rows have the exact required shape and contain JSON strings;
7. whether each decoded rational string matches the ASCII grammar and canonicality rules;
8. whether each input and configured resource limit is respected, in the normative order.

The verifier must not accept a parsed object, normalized rational, row grouping, or resource classification supplied by the solver.

### 3.3 What may be shared

Recommended Phase Zero policy:

| Layer | Recommendation | Reason |
|---|---|---|
| Raw bytes | Same immutable byte sequence may be supplied to both components | It is the object under verification |
| JSON library | May be shared only as a named trusted dependency, with its version and known behavior recorded | Full parser independence can be expensive; the risk must remain visible |
| Strict JSON contract adapter | Separate implementation and tests | Duplicate keys, token forms, structure, and trailing data are contract-critical |
| Rational lexical validator | Separate implementation; no shared solver helper | Prevent common grammar/canonicalization defects |
| Rational arithmetic primitives | May use the same language big-integer runtime, explicitly recorded | Eliminating all shared runtime trust is unrealistic |
| Rational normalization / grouping | Independently implemented in verifier | These operations affect mathematical classification |
| Solver reconstruction | Never imported or called by verifier | Candidate generation cannot be its own authority |

A stronger assurance tier may use a different JSON implementation and runtime for the verifier. That is useful if the first implementation reveals parser-library risk or if the project later needs higher assurance. It should not be claimed merely because the code lives in another file or package.

### 3.4 Important limitation

Two parsers do not create absolute independence. They may share a Unicode implementation, JSON library, runtime, operating system, or mistaken interpretation of the written specification. The project should publish a **trusted computing base (TCB)** list rather than claim “fully independent” verification.

The most important requirement is independent validation of the original bytes against an unambiguous contract, not a superficial count of parser modules.

## 4. Decision B — semantic certificates versus canonical certificates

### 4.1 Three different properties

These must not be conflated:

- **Semantic validity:** the certificate proves the status it accompanies.
- **Producer determinism:** the same implementation and configuration produce the same output bytes for the same input.
- **Cross-implementation canonicality:** every conforming implementation must produce exactly the same certificate and serialization.

Semantic validity is necessary for correctness. Producer determinism is useful for reproducibility. Cross-implementation canonicality is a stronger interoperability property and is not automatically necessary.

### 4.2 Recommended contract

Require:

1. A producer follows a deterministic selection procedure, so its own output is reproducible.
2. The verifier checks the certificate's schema and mathematical meaning, not whether it matches the producer's preferred selection.
3. Any semantically valid certificate allowed by the schema is accepted.
4. If byte-for-byte reproducibility is needed for a specific artifact, define canonical serialization separately from mathematical validity.

This avoids rejecting a correct implementation solely because it selected a different valid witness.

### 4.3 Per-certificate implications

**CONFLICT**

A valid certificate consists of two in-range row indices whose x-values are exactly equal and whose y-values differ. The producer can use the PR #16 deterministic rule (smallest second index, paired with the first earlier row at that x). The verifier should accept any valid pair unless the contract explicitly makes canonical pair selection normative.

**DEGREE_VIOLATION**

A valid certificate must identify exactly d+2 input rows with pairwise distinct x-values and prove a nonzero divided difference of order d+1 in the certificate's specified order, or use another explicitly permitted independently checkable witness. If the row order is part of the certificate schema, the verifier must evaluate the witness in that order. It should not require the producer's exact row-selection algorithm if another valid subset proves the same claim.

**TWO_SOLUTIONS**

A valid certificate contains two distinct canonical coefficient vectors, each of degree at most d, and both evaluate exactly to every distinct observation. The producer may use the construction in v0.2 (interpolant plus product of x-differences). The verifier should not require that exact construction if any other pair satisfies the semantic conditions.

### 4.4 Adversarial acceptance cases

The verifier test suite must include:

- a valid non-first conflict pair when multiple conflicting groups exist;
- a valid alternative d+2 subset proving degree violation;
- a valid pair of solutions different from the producer's preferred construction;
- a malformed certificate that happens to contain plausible row indices;
- a mathematically valid witness with a noncanonical rational spelling, which must be rejected if canonical output grammar applies;
- a valid witness whose extra metadata is wrong, which must be rejected as a contract failure.

The test suite must not accidentally enforce canonicality if the accepted contract promises only semantic validity.

## 5. Decision C — who owns invalid and resource statuses?

### 5.1 Three categories, not one

The specification should distinguish:

1. **Deterministic input/resource classification:** raw input exceeds a named, deterministic contract limit or violates syntax/structure.
2. **Mathematical classification:** the admitted input is RECOVERED, INSUFFICIENT_DATA, or INCONSISTENT_DATA.
3. **Operational interruption:** timeout, memory kill, process crash, host failure, or infrastructure interruption prevents a result.

The third category must not be silently converted into either of the first two or into a mathematical conclusion.

### 5.2 Recommended responsibility

Both solver and verifier independently classify categories 1 and 2 from the original raw bytes and configuration. The verifier receives the proposed output bytes, reparses the input, recomputes the expected input classification and precedence, and checks that the output status is justified.

An outer runner owns category 3. It records an operational outcome outside the mathematical status vocabulary (or uses a separately specified operational envelope). If a process is interrupted before output verification, the runner reports “no verified result”; it does not claim that the verifier proved a solver status.

### 5.3 Deterministic precedence

The contract must specify one exact sequence, including the behavior when several conditions are violated simultaneously. Under the current v0.2 order, the intended sequence is:

1. raw input byte limit;
2. UTF-8 / JSON parse and structural validity;
3. degree-bound lexical form and bound;
4. row-count limit;
5. each rational string in document order: length limit, grammar, digit-count limit, coprimality;
6. mathematical repeated-x and interpolation classification;
7. output-size limit for fields actually emitted.

The exact order needs careful revision: v0.2 currently describes JSON parsing and structure before degree-bound checks, but a parser must avoid unsafe conversion of a huge degree-bound token. Therefore, v0.3 should require a lexical/token-aware preflight that can recognize an oversized valid integer token without converting it, while still preserving the declared precedence. It must state whether a token that is both malformed and oversized is INVALID_INPUT or RESOURCE_LIMIT.

A parser library's own integer conversion exception must never determine the public status. The contract, not the runtime's arbitrary digit ceiling, owns the classification.

### 5.4 Operational failures

A timeout or memory kill depends on the environment and scheduling. It is not a deterministic property of the mathematical input. The runner must preserve:

- raw input and configuration;
- solver exit/termination information;
- whether output bytes were produced;
- verifier outcome, if verification ran;
- timeout/memory thresholds and measurement method.

Never map a crash, failed verifier, timeout, or memory kill to INCONSISTENT_DATA. A failed verifier means “proposed output not accepted”; it does not prove the opposite mathematical status.

## 6. Adversarial scenarios that the revised contract must settle

| Scenario | Required contract behavior |
|---|---|
| Duplicate top-level `degree_bound` keys | Reject as BAD_STRUCTURE; do not accept parser-dependent first/last value |
| Duplicate observation/object keys | Reject duplicate keys wherever objects are permitted |
| Degree token with thousands of digits | Classify by lexical preflight; never rely on runtime integer conversion |
| Degree token `3e0`, `3.0`, `-0`, or `+3` | Reject lexical form |
| Valid integer token above MAX_DEGREE_BOUND | RESOURCE_LIMIT, if that is the chosen v0.2 policy |
| Malformed integer token that is also long | Define precedence explicitly; do not let parser exception decide |
| Rational string with escaped ASCII digits | Decode JSON string, then apply rational grammar to decoded content |
| Rational string containing non-ASCII digit | Reject BAD_RATIONAL |
| Two conflicting x-groups | Producer deterministic; verifier accepts any semantically valid conflict pair |
| Two different valid TWO_SOLUTIONS certificates | Both accepted |
| Solver reports INVALID_INPUT for valid raw input | Verifier rejects output |
| Solver reports RESOURCE_LIMIT for an input below all deterministic limits | Verifier rejects output unless a separately documented operational limit applies |
| Solver times out after partial output | Runner records interruption; partial output is not a verified result |
| Verifier crashes | Report verification unavailable/failure; never infer mathematical inconsistency |

## 7. Cross-check of current PR #16 and PR #17 proposals

### PR #16

The proposed deterministic conflict selection rule is coherent as a producer rule: scanning rows in increasing k and pairing with the first earlier same-x row that differs selects the smallest second index. The note correctly separates this from the verifier's semantic check.

The Newton recurrence is explicit and useful for a certificate format, but a normative contract must also state exact index ranges and whether the certificate row order is required to be the producer's chosen order or merely the order in which the verifier checks the supplied witness.

The bit bounds are algorithm-conditional. They do not settle the parser, status precedence, runtime memory, or wall-clock contract.

### PR #17

The role separation is directionally sound. However, “Parser B independently parses” should be made testable by naming exactly which checks cannot be shared. The note should also distinguish a shared JSON decoding library from a shared SPLY-specific parser/normalizer. A shared third-party decoder is still part of the TCB, even if Parser A and Parser B have separate adapters.

The proposed verifier scope correctly includes invalid and resource statuses, but v0.2 currently says these statuses are “covered by tests” and only explicitly permits a shared rational parser. v0.3 should make the verifier's independent raw-byte classification responsibility normative.

## 8. Suggested normative wording for a future v0.3

The following is candidate wording, not an edit to v0.2:

> The verifier MUST receive the original input bytes and configuration. It MUST independently validate the input syntax, structure, canonical rational forms, and deterministic input limits. It MUST NOT consume the solver's parsed or normalized input representation, status classification, row grouping, or intermediate state. The verifier MUST NOT import solver-specific parsing, rational normalization, reconstruction, or certificate-generation code. A shared low-level JSON decoding library or integer runtime, if any, MUST be identified in the implementation's trusted-computing-base record; SPLY-specific validation of tokens, keys, rational grammar, limits, and mathematical semantics MUST be independently implemented and tested.
>
> A producer MUST be deterministic for identical input bytes and configuration, except for separately defined operational interruptions. The verifier MUST accept any certificate that satisfies the normative schema and proves the associated status; it MUST NOT require a particular witness selection unless the schema explicitly declares that selection canonical.
>
> The solver and verifier MUST independently classify deterministic input validity and resource limits from the original bytes under the same normative precedence. An external runner MUST classify process-level timeout, memory termination, crash, and infrastructure failure as operational outcomes, never as mathematical statuses. A failed verification MUST NOT be interpreted as proof of the opposite mathematical result.

## 9. Required tests before these decisions can be accepted

1. Raw-byte corpus for duplicate keys, BOM, invalid UTF-8, trailing data, NaN/Infinity, escaped strings, non-ASCII digits, and deep nesting.
2. Token-level tests for huge integer literals, including malformed-and-oversized combinations and exact boundary values.
3. Differential parser tests that compare solver and verifier classifications but also compare each against hand-authored expected outcomes; agreement alone is insufficient.
4. Rational grammar tests independently implemented on both sides.
5. Certificate acceptance tests with multiple semantically valid alternatives.
6. Output mutations for false statuses, extra fields, malformed witnesses, and valid witnesses with incorrect metadata.
7. Resource precedence tests where two or more limits are exceeded simultaneously.
8. Runner tests for timeout, memory kill, crash, partial output, and verifier interruption.

No test in this list has been implemented or executed by this document.

## 10. Decisions requested from the owner

After reviewing this analysis, the owner should eventually decide:

- **A — Parser boundary:** accept independent SPLY-specific validation with a named shared low-level JSON/BigInt TCB, or require a different JSON parser/runtime for the verifier from the start?
- **B — Certificates:** accept semantic certificates with deterministic producer output, or require cross-implementation canonical witnesses?
- **C — Status ownership:** require the verifier to independently classify deterministic invalid/resource statuses, with process-level failures owned by the runner?

Recommended defaults are the first option in A, semantic certificates in B, and independent verifier classification plus runner-owned operational outcomes in C.

These choices should be recorded only after owner review and then incorporated into a revised specification. Do not patch v0.2 piecemeal.

## 11. Explicit non-claims

- This note is not an independent external review.
- No second AI or human reviewer participated in preparing it.
- No production code was implemented.
- No parser, solver, verifier, or test suite was executed.
- No formal proof of implementation correctness is claimed.
- No owner decision is assumed.
- No v0.2 normative text is changed.
- The implementation gate remains CLOSED.
