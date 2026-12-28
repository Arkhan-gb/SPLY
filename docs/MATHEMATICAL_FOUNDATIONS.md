# Mathematical Foundations — Initial Research Specification

**Status:** Draft for review. Establishes questions and constraints; not a complete theory or engine specification.

## 1. Problem formulation
A first Function Discovery task may use dataset
`D = {(x_i, y_i)}_{i=1}^n`, optional constraints `C`, and declared domain `X`.

The question is not merely “which formula passes through these points?” It is: under a stated hypothesis class, domain, data model, and complexity criterion, which candidates are consistent with observations and constraints, and what evidence supports their use beyond observed data?

A future specification must define input types, precision, exact/noisy/interval observations, domain/codomain, allowed operators/constants, supplied constraints, interpolation/extrapolation target, objective, and computational budget.

## 2. Non-identifiability
Finite observations generally do not determine a unique function. Many functions may agree at all observed points and differ elsewhere. Candidate ranking is conditional on the declared hypothesis class and scoring rule. Simplicity is an inductive bias, not proof. Additional observations can distinguish alternatives.

## 3. Evidence levels
1. **Training agreement:** agreement on observations used during search.
2. **Held-out performance:** performance on data withheld from candidate generation.
3. **Robustness:** stability under reasonable perturbations/noise assumptions.
4. **Symbolic verification:** a suitable symbolic method establishes a stated identity under explicit assumptions/domain.
5. **Formal proof:** an accepted proof in a specified formal system.
6. **Scientific adequacy:** empirical design, uncertainty, domain knowledge, and causal reasoning where relevant.

These levels are not interchangeable. Reports must state which level was achieved.

## 4. Equivalence and domains
Expressions may be syntactically different but equivalent on a specified domain; similar-looking expressions may have different domains or branch behavior. A future engine must define grammar, supported functions, domains/singularities, parameters, equality semantics, simplification assumptions, and support for piecewise/complex values. Finite numerical agreement alone does not establish equivalence.

## 5. Independent verification
Discovery proposes candidates; verification evaluates explicit claims using methods independent from candidate generation where practical. A timeout, unsupported operation, or “unknown” remains unresolved, not rejected.

## 6. Uncertainty and result states
Potential states:
- `VERIFIED`: a specific claim is established by an appropriate named method under stated assumptions.
- `UNVERIFIED`: candidate exists but required claim is not established.
- `REJECTED`: a specific claim is contradicted by valid evidence, such as a counterexample in the declared domain.
- `UNKNOWN`: available procedures cannot decide.

Attach states to claims, not vaguely to expressions. A candidate can satisfy exact input constraints while remaining unverified as a general explanation.

## 7. Complexity and model selection
Complexity penalties, including MDL-inspired criteria, may discourage unnecessarily elaborate candidates. Their formulation, units, noise model, and tuning require experimental justification. No score is universal mathematical truth; compare baselines and report sensitivity.

## 8. Future domains
Integral Discovery must distinguish finding an antiderivative in a chosen class, an elementary antiderivative, special-function forms, and nonexistence within a precisely defined class. Theorem Discovery must distinguish conjecture generation from proof; examples do not prove universal claims. These are future tracks, not part of the first implementation.

## 9. Open Phase Zero questions
1. What function grammar is appropriate for the first benchmark?
2. How are exact/noisy observations represented?
3. What train/validation/test protocol prevents leakage?
4. Which baselines are fair?
5. How are complexity and search budgets measured?
6. Which claims are numerical, symbolic, or formally verifiable?
7. How should ambiguity and competing candidates be reported?

Resolve these before implementation.
