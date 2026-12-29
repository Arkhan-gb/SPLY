# SPLY Core Discovery Capability — Pattern and Relationship Synthesis

**Status:** Owner-requested strategic direction; proposed technical design; not implemented.  
**Scope:** Long-term core product capability. Does not replace ADR-0001 or authorize implementation of the current polynomial experiment.

## 1. Purpose

The central ambition of SPLY is to help investigate how pieces of information fit together. The system should detect patterns inside individual datasets, identify relationships across different sources, and assemble those relationships into candidate explanations. Where the evidence and domain allow, an explanation may take the form of an equation. Other valid forms include symbolic rules, graphs, invariants, classifications, mathematical structures, or scientific models.

The metaphor is a puzzle: each observation is a piece, and the engine investigates which arrangements are consistent with the available evidence. The system must also be able to say when pieces do not fit, when multiple arrangements remain possible, or when important pieces are missing.

## 2. Intended engine capabilities

1. **Input and context understanding:** identify variables, units, domains, timestamps, labels, constraints, source provenance, and data quality.
2. **Pattern detection:** investigate trends, repetition, differences, ratios, periodicity, symmetry, clusters, dependencies, and other domain-appropriate structures.
3. **Relationship discovery:** connect variables, events, entities, and patterns within and across datasets without discarding source provenance.
4. **Hypothesis assembly:** combine compatible relationships into candidate equations, rules, graphs, or models.
5. **Alternative generation:** preserve multiple explanations when evidence does not select a unique one.
6. **Candidate evaluation:** compare explanatory fit, simplicity, consistency with known constraints, robustness, and computational cost.
7. **Evidence-gap analysis:** identify what cannot yet be inferred and suggest useful additional observations or experiments where possible.
8. **Independent verification:** test explicit claims using methods separate from candidate generation.
9. **Explanation and traceability:** show which observations support each relationship, which assumptions were used, what was tested, and what remains uncertain.
10. **Knowledge accumulation:** preserve reproducible experiment records and prior findings as aids to future search, never as substitutes for proof or evidence.

## 3. Scientific safeguards

- A pattern is not automatically a causal relationship.
- Correlation does not establish causation.
- A candidate equation that fits observed points is not automatically the true generating law.
- Finite data can be consistent with many different explanations.
- Simplicity is a useful selection principle, not proof of truth.
- Conflicting evidence must be reported, not hidden.
- Missing data, measurement uncertainty, units, sampling bias, and domain restrictions must be represented explicitly.
- Discovery and verification remain separate.
- A failed search is not proof that no explanation exists.
- Outputs must distinguish verified claims, empirical support, hypotheses, and unknowns.

## 4. Relationship to the first experiment

The accepted first experiment remains exact recovery of univariate polynomials over Q from finite, exact, noise-free rational observations under a declared degree bound. It calibrates exact representation, reconstruction, classification, and verification. It does not implement or validate cross-source scientific discovery.

The broad pattern-synthesis capability must be developed incrementally through separately specified engines and evaluation protocols. It must not be smuggled into the first experiment or used to weaken its narrow acceptance criteria.

## 5. Evaluation questions for future research

- Can the engine recover known relationships on reproducible benchmarks?
- Does it identify relationships across sources when source provenance and units are preserved?
- Does it retain multiple candidates when the data are non-identifying?
- Can it distinguish interpolation from extrapolation and causal from merely associational claims?
- Does it outperform established baselines on accuracy, robustness, interpretability, cost, and reproducibility?
- Can independent procedures verify the claims the engine makes?
- Can researchers understand why a candidate was proposed and what evidence would refute it?

## 6. Competitive and research context

This direction overlaps with established research in symbolic regression, equation discovery, scientific machine learning, causal discovery, knowledge graphs, and AI-assisted scientific discovery. SPLY must benchmark against relevant existing methods rather than claim novelty from the broad idea alone.

Potential starting references include:
- PySR and symbolic regression research: https://github.com/MilesCranmer/PySR
- AI Feynman: https://pmc.ncbi.nlm.nih.gov/articles/PMC7159912/
- AI co-scientist (Google Research): https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/
- Review of automated scientific discovery: https://link.springer.com/article/10.1007/s10994-025-06955-2

These references are examples for a future state-of-the-art review, not endorsements or proof that SPLY has a unique advantage.

## 7. What would make SPLY meaningfully differentiated

A plausible differentiation hypothesis is not simply “find equations.” It is an integrated, evidence-traceable workflow that connects heterogeneous information, preserves provenance and constraints, assembles competing explanations, actively identifies what evidence is missing, and subjects each claim to independent verification. This hypothesis must be tested against existing systems and real research workflows before it can support a business claim.

## 8. Current status

- Strategic direction: requested by the project owner.
- Technical architecture: proposal requiring research and review.
- Implementation: not started.
- Demonstrated scientific discoveries: none claimed.
- Immediate priority remains the Phase Zero review and closure of the polynomial recovery specification.
