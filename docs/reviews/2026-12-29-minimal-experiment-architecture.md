# Minimal architecture boundaries for the first SPLY experiment

- Date: 2026-12-29
- Base: `main` at `efb3542e2fd33b5f2dcd3b17eddc19f40f999171`
- Authority: Project Charter, ADR-0001, and the still-unaccepted polynomial recovery v0.2 draft
- Status: architecture proposal for review; not an accepted design
- Implementation status: no software created or authorized

## 1. Decision this document is trying to avoid

Do not build a general discovery platform to run the first polynomial calibration experiment.

The first experiment needs a narrow, auditable path from raw observations to a mathematical result, independent checking, and reproducible evidence. It does not yet need:
- a plugin system or dynamically loadable engines;
- a general-purpose symbolic expression language;
- a graph database or knowledge graph;
- distributed orchestration, queues, agents, or microservices;
- a persistent learning system;
- a user interface, web API, or production deployment framework;
- a universal claim/evidence ontology.

Those may become justified by later experiments. They are not prerequisites for exact univariate polynomial recovery.

## 2. Proposed logical boundaries

The proposal has six logical roles. They may initially live in a small repository and run in one process or a few command-line processes; logical separation does not imply microservices.

### B1 — Raw case and configuration

Responsibilities:
- preserve exact input bytes;
- preserve the exact limits/configuration used;
- assign a case identifier and content hashes;
- keep hidden generator metadata outside the candidate's accessible input.

Must not:
- normalize or rewrite source input before it is recorded;
- infer expected outcomes from the hidden generating polynomial.

### B2 — Candidate input boundary and generator

Responsibilities:
- parse the input under the normative grammar;
- classify malformed input and deterministic input limits;
- represent rationals exactly;
- implement the selected recovery/classification algorithm;
- produce a result in the output contract.

Internal parser and algorithm details are not trusted by the verifier.

### B3 — Independent verifier

Responsibilities:
- receive original input bytes, configuration, and proposed output bytes;
- parse and validate those bytes independently under the agreed fault model;
- recompute input facts needed for checking;
- verify coefficients, exact observation matches, degree, uniqueness conditions, status-specific certificates, and output limits;
- return claim-level verification findings or an operational inability to verify.

Must not:
- import candidate-generation code or trust its status flag;
- import oracle solve/classify routines;
- convert a failed check into the opposite mathematical status.

### B4 — Evaluation oracles and witness checking

Responsibilities:
- provide independent expected classifications for test cases;
- compare exact coefficient vectors for uniquely determined cases;
- check oracle disagreements and generated expected outcomes;
- validate hand-derived and certificate-derived fixtures.

This is evaluation infrastructure, not a dependency of the candidate generator or production verifier. Oracle A/B and witness checker remain separate roles even if initially invoked by one test command.

### B5 — Test harness and adversarial corpus

Responsibilities:
- run frozen fixtures, generated cases, permutations, boundary cases, and mutations;
- invoke candidate, verifier, and oracles through explicit interfaces;
- preserve raw inputs, outputs, logs, seeds, versions, and failure artifacts;
- report false acceptance, false rejection, incompleteness, unresolved oracle disagreement, and operational failure separately.

Must not:
- rewrite expected results automatically after a failure;
- expose hidden generator state to the candidate or verifier;
- discard timeouts, crashes, skipped cases, or unresolved results.

### B6 — Experiment report and provenance

Responsibilities:
- record source commit IDs, tool/runtime/dependency versions, configuration, fixture-suite hash, seeds, environment, commands, timing and memory method;
- link each claim to raw case and verification evidence;
- distinguish mathematical status from verifier status and runner status;
- make the report reproducible.

A database is not required for the first experiment. Immutable files and a manifest are sufficient until measured needs justify persistence.

## 3. Data flow

The intended flow is:

1. A case is created; raw bytes and configuration are recorded and hashed.
2. The candidate boundary reads the raw bytes and configuration.
3. The candidate generator emits proposed output bytes or an operational failure.
4. The independent verifier receives the original bytes, configuration, and exact proposed output bytes.
5. Evaluation oracles independently classify the case; witness checking validates available mathematical evidence.
6. The harness compares candidate, verifier, and oracle findings without allowing one role to silently overwrite another.
7. The report stores all artifacts and labels any disagreement as unresolved until investigated.

The candidate generator does not receive oracle answers or hidden generator metadata. The verifier does not receive candidate internals. The report does not collapse a runner timeout into a mathematical result.

## 4. Interface contracts before code

Define these interfaces in the specification before choosing implementation libraries:

| Interface | Input | Output |
|---|---|---|
| Candidate | raw input bytes + limits | output bytes or runner outcome |
| Verifier | raw input bytes + limits + output bytes | verification findings / cannot-verify outcome |
| Oracle | raw case + declared test metadata as appropriate | expected classification and evidence |
| Witness checker | raw case + proposed mathematical witness | valid / invalid / unknown with reason |
| Harness | case manifest + component commands | immutable run artifacts and metrics |
| Reporter | run manifest + artifacts | reproducible report |

The exact JSON schemas, process exit codes, timeout behavior, output-byte limit, and verification result vocabulary remain open until the normative contract is resolved.

## 5. Independence without unnecessary duplication

Independence should be applied where it detects meaningful shared failure modes, not by duplicating every line of infrastructure.

Required separation:
- verifier mathematical checking from candidate generation;
- verifier parsing/validation from the candidate parser to the extent selected by the fault model;
- reference oracle algorithms from candidate and verifier;
- hidden test-generation metadata from candidate and verifier;
- expected-result adjudication from the component being evaluated.

Potentially shareable infrastructure, if explicitly reviewed:
- immutable artifact storage format;
- run-manifest schema;
- logging and timing utilities;
- command invocation wrapper;
- fixture serialization conventions.

Any shared rational arithmetic or JSON parsing library must be recorded as a common-mode dependency. Sharing a library does not invalidate all independence, but it narrows the fault claims that the evidence can support.

## 6. Minimal first vertical slice

After (and only after) owner acceptance of the specification and implementation plan, the smallest useful prototype should demonstrate one complete, inspectable path:

- one valid input with exactly d+1 distinct rational x-values;
- one exact candidate polynomial;
- one independent verifier acceptance;
- one deliberately mutated coefficient rejected by the verifier;
- raw input/output bytes, configuration, commit IDs, and a reproducible report.

This vertical slice tests the interfaces and the separation of roles. It is not sufficient to exit Phase One. Subsequent increments add insufficient-data certificates, conflicts, degree violations, invalid input, resource boundaries, and the frozen adversarial corpus.

Do not start by implementing all future discovery domains or a generalized hypothesis engine.

## 7. Deployment shape

Initial deployment should be the simplest shape that preserves the boundaries:
- a single repository;
- deterministic command-line entry points or equivalent callable interfaces;
- one test harness;
- local immutable run artifacts;
- no network service or distributed execution requirement.

Whether candidate and verifier run in separate processes is an implementation/security decision to be made after the threat model and resource limits are accepted. Separate processes improve fault containment but do not, by themselves, prove implementation independence.

## 8. Architecture acceptance questions

Before this proposal becomes an accepted architecture:
1. Does the owner agree that the first experiment should use a deliberately narrow architecture rather than a generalized discovery platform?
2. Which parser independence tier is required for the verifier?
3. Which output-byte limit and runner contract will be normative?
4. Are Oracle A, Oracle B, and a witness checker all required for the frozen acceptance corpus?
5. What minimum process isolation is justified by the threat model?
6. Which artifacts must be retained, and for how long?
7. Which exact Phase Zero gates must pass before the vertical slice is authorized?

## 9. Explicit non-claims

- This is a logical boundary proposal, not a final architecture decision.
- No programming language, framework, database, parser, rational library, or deployment stack is selected.
- No software, CLI, API, verifier, oracle, harness, or report generator was implemented.
- The proposal does not claim that six logical roles require six executables or services.
- The first vertical slice is not authorized until the owner accepts the specification and a separate implementation plan.
- The broader SPLY discovery vision remains a research direction, not a capability delivered by this experiment.
