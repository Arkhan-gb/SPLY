# SPLY — PROJECT CHARTER

**Project:** SPLY — Mathematical & Scientific Discovery System  
**Document:** Project Charter  
**Version:** 0.1  
**Status:** Initial Draft — Phase Zero  
**Project Stage:** Research and Architecture Definition

---

## 1. Project Identity

SPLY is a proposed computational research system designed to investigate, discover, formulate, explore, and verify mathematical structures and scientific models from available information.

The system aims to go beyond conventional numerical fitting by investigating the mathematical structures that may explain observed data, relationships, sequences, and phenomena.

SPLY is intended to become an extensible platform for mathematical and scientific discovery.

## 2. Vision

Develop a computational system capable of assisting mathematical and scientific investigation through automated hypothesis generation, structured exploration, independent verification, and accumulated experimental knowledge.

The long-term vision includes the investigation of:

- Mathematical functions and relationships.
- Integrals and symbolic mathematical structures.
- Mathematical conjectures and theorems.
- Geometric and algebraic structures.
- Mathematical models of natural phenomena.
- Patterns and relationships in scientific observations.

These capabilities represent research directions, not currently implemented features.

## 3. Mission

SPLY's central discovery capability is to connect patterns and relationships across observations and information sources, assemble them into candidate explanations, and express those explanations as equations, rules, or structured models whenever appropriate. This is a core product direction, not a promise that every dataset has a discoverable or unique governing law.


To develop reliable computational methods that transform available mathematical and scientific information into testable hypotheses, systematically investigate possible explanations, and evaluate the validity and limitations of resulting discoveries.

## 4. Core Scientific Principles

### 4.1 Mathematical Correctness

Mathematical validity takes priority over search speed or apparent sophistication.

### 4.2 Evidence and Verification

Every proposed discovery must have an identifiable basis for evaluation.

Numerical agreement must not be confused with mathematical proof.

### 4.3 Reproducibility

Experiments must preserve sufficient information to be repeated and independently evaluated.

### 4.4 Explicit Uncertainty

The system must distinguish verified results, plausible hypotheses, unresolved candidates, and failed searches.

### 4.5 Independent Verification

Discovery mechanisms must not be the sole authorities responsible for validating their own results.

### 4.6 Computational Efficiency

Search procedures must operate under measurable computational budgets and justify the cost of increasingly expensive strategies.

### 4.7 Scientific Traceability

The origin, assumptions, transformations, and verification history of each result should be recorded.

## 5. Long-Term Research Directions

The following research directions define the intended scope of SPLY.

| Research direction | Intended capability |
|---|---|
| Function Discovery | Investigate functions consistent with observations and constraints. |
| Integral Discovery | Investigate antiderivatives, integration structures, and special functions. |
| Theorem Discovery | Formulate conjectures, investigate mathematical relationships, and support formal proof development. |
| Scientific Model Discovery | Investigate mathematical models for observed scientific phenomena. |
| Structural Discovery | Explore algebraic, geometric, combinatorial, and other mathematical structures. |

These directions will be developed independently and introduced only when their mathematical foundations and evaluation methods are sufficiently defined.

## 6. Initial Development Scope

The first research direction will be Function Discovery.

The initial system will investigate whether mathematical expressions can be identified from finite sets of observations and additional constraints.

The first experimental scope will include:

- Numerical point sets.
- Basic sequence patterns.
- Polynomial relationships.
- Selected elementary functions.
- Symbolic candidate generation.
- Candidate complexity evaluation.
- Independent numerical and symbolic verification.
- Testing against observations not used during candidate generation.

The system must explicitly account for the fact that finite observations generally do not uniquely determine a mathematical function.

## 7. Scientific Limitations

SPLY must not claim that:

- A candidate is the unique explanation of finite observations without sufficient justification.
- Numerical agreement constitutes a formal proof.
- Failure to find a solution demonstrates that no solution exists.
- A mathematically fitting expression necessarily describes a real-world phenomenon.
- A discovered correlation establishes causation.

All findings must be presented with their assumptions, limitations, and available evidence.

## 8. Architectural Philosophy

The proposed architecture will separate shared infrastructure from specialized mathematical engines.

The shared core will provide common capabilities for:

- Input and mathematical representation.
- Pattern analysis.
- Hypothesis generation.
- Search orchestration.
- Verification infrastructure.
- Experiment tracking.
- Learning and knowledge management.

Specialized engines will implement the mathematical methods and validation requirements appropriate to their respective domains.

## 9. Initial Success Criteria

The first research milestone will be considered successful when SPLY can:

1. Receive a defined set of mathematical observations.
2. Analyze relevant patterns.
3. Generate candidate mathematical expressions.
4. Rank candidates using documented criteria.
5. Evaluate candidates on independent observations.
6. Verify supported mathematical properties.
7. Report uncertainty and limitations.
8. Record reproducible experimental results.
9. Measure computational cost.

Success will be assessed through controlled experiments and comparison against established baseline methods.

## 10. Non-Goals of the Initial Stage

The initial implementation will not attempt to:

- Discover arbitrary mathematical truths.
- Automatically prove unrestricted mathematical theorems.
- Model every natural phenomenon.
- Replace mathematicians or scientific researchers.
- Guarantee unique solutions from insufficient information.
- Implement every proposed research direction simultaneously.

## 11. Development Philosophy

SPLY will be developed through incremental research and engineering milestones.

Architectural decisions must be documented. Mathematical assumptions must be explicit. Experiments must be reproducible. Implementations must be tested.

Complexity must be justified by measurable benefits.

The project will prioritize scientific reliability over superficial feature count.

## 12. Project Status

SPLY is currently in Phase Zero: project definition, scientific foundations, architectural design, and research planning.

No implementation capabilities are claimed at this stage.

---

**End of Project Charter — Version 0.1**
