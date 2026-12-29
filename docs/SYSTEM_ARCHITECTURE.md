# System Architecture — Proposed Phase Zero Design

**Status:** Proposal for review; not implemented.

## 1. Goals
Separate discovery from verification; keep shared infrastructure reusable without forcing domains into one abstraction; preserve experiment traceability; bound search; keep interfaces/persistence/UI outside mathematical reasoning; permit future engines without premature implementation.

## 2. Logical components

### Core discovery capability — cross-information pattern synthesis (proposed)
The engine should be designed to:
1. Detect local patterns and useful features in each input source.
2. Represent entities, variables, events, constraints, units, provenance, and candidate relationships.
3. Connect related evidence across sources while preserving where each observation came from.
4. Assemble candidate explanations from those relationships, including equations, symbolic rules, graphs, and mathematical structures where suitable.
5. Rank alternatives using fit, simplicity, consistency with constraints, robustness, and evidence quality.
6. Identify missing information and, where useful, recommend the next observation that could distinguish competing explanations.
7. Send each candidate and its explicit claims to independent verification.

This capability is the central long-term product direction. It is not a claim that the system can infer causation, discover a unique law from arbitrary finite data, or automatically establish scientific truth. The first polynomial experiment remains a narrow calibration milestone, not the full discovery engine.


### Shared core (proposed)
1. **Input & Representation:** validate input and preserve units, domains, precision, provenance, constraints.
2. **Pattern Analysis:** descriptive features such as differences, ratios, monotonicity, periodicity, symmetry, and growth indicators where applicable.
3. **Hypothesis Generation:** controlled interface for domain-specific candidate generators.
4. **Search Orchestration:** allocate budgets, select strategies, manage candidate queues, stopping criteria.
5. **Verification:** evaluate explicit claims using methods independent from discovery where practical.
6. **Experiment & Knowledge Records:** store configurations, versions, results, evidence, resource usage.

### Specialized engines (future)
Function Discovery; Integral Discovery; Theorem/Conjecture Discovery; Scientific Model Discovery; Structural Discovery. Each owns domain semantics, search space, constraints, and verification requirements. Do not create empty engine packages until a concrete specification and milestone justify them.

### Interfaces/infrastructure (future)
CLI, API, visualization, storage adapters, dataset loaders, and orchestration integrations call stable application interfaces; they do not contain mathematical truth or domain logic.

## 3. Conceptual flow
1. Receive typed problem and validate representation.
2. Extract features and constraints.
3. Select justified strategies under a budget.
4. Generate and rank candidate hypotheses.
5. Evaluate on independent observations/tests.
6. Submit explicit claims to verification.
7. Record evidence, uncertainty, runtime, memory, configuration.
8. Report assumptions, alternatives, and limitations.

## 4. Separation of concerns
Discovery cannot certify its own candidate as proven. Learning may recommend strategies, never determine truth. Orchestration controls workflow/resources, not validity. Persistence does not upgrade evidence. UI language reflects actual verification.

## 5. Proposed interfaces (not finalized)
Potential contracts: `ProblemSpec`, `Candidate`, `SearchBudget`, `VerificationClaim`, `VerificationResult`, `ExperimentRecord`. Names are illustrative; do not implement before first engine spec defines semantics.

## 6. Strategy selection
Hybrid adaptive search is a research hypothesis, not an accepted decision. Possible methods to benchmark: cheap pattern analysis, guided symbolic expression search, complexity-aware ranking/MDL, feature-based strategy selection, active observation selection, independent verification. Do not run every strategy by default; justify cost and stopping rules.

## 7. Potential evaluation metrics
Verified claim rate, solve rate, held-out performance, robustness, candidate count/diversity, runtime, peak memory, cost per verified result, reproducibility, uncertainty calibration. Operationally define metrics before claiming improvement.

## 8. Open decisions
Language/build system, symbolic/numeric dependencies, expression grammar, experiment storage, CLI/API, formal proof integration, engine interfaces/versioning. Evaluate and record each material choice as an ADR.
