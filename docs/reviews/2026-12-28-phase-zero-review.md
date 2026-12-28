# Independent review of the Phase Zero documents

- **Date:** 2026-12-28
- **Reviewer:** Claude (model: Claude Sonnet 5.6), role: mathematical and architecture reviewer
- **Base commit:** `d3fa162` (main, after PR #1)
- **Status:** PROPOSED — nothing here is an accepted decision; no reviewed document was edited.

## Verdict
The documents are honest about what does not exist and state the main epistemic limits correctly. They are not yet sufficient to start a prototype: the first problem is not defined.

## Findings

### F1. The task itself is ambiguous (blocking)
`PROJECT_CHARTER.md` §6 and `docs/MATHEMATICAL_FOUNDATIONS.md` §1 do not choose between:
(a) recovering a known generating expression, (b) predicting unseen values, (c) modelling noisy data.
Each needs different data, metrics and failure conditions. **Proposal:** v0 targets (a) on exact, noise-free data.

### F2. Held-out data can be uninformative (blocking for the protocol)
`f(x)=x` and `g(x)=x+sin(πx)` are equal at every integer and differ by 1 at x=0.5. Any train/test split drawn only from integers cannot separate them.
Also, `2^(x-1)` and the degree-4 interpolant of x=1..5 agree on all five points and give 32 and 31 at x=6.
**Proposal:** the protocol must declare the sampling design of each split (interpolation, off-grid, extrapolation), not only say "held-out".

### F3. Grammar choice decides what "verified" can mean (blocking)
By Richardson's theorem, deciding whether an expression is identically zero is undecidable for a class built from rationals, π, ln 2, x, +, −, ×, composition, sin, exp and abs.
For polynomials and rational functions with rational coefficients, identity is decidable by exact normal form (for rational functions, the domain excluding poles must be tracked separately).
**Proposal:** v0 grammar = univariate polynomials over Q, then rational functions. Add elementary functions later, with `UNKNOWN` as an expected outcome.

### F4. "Evidence levels" are not an ordered scale
Foundations §3 numbers six "levels" and asks reports to say which was achieved. They are largely independent: a proved identity says nothing about scientific adequacy, and robustness does not precede symbolic verification.
**Proposal:** report them as separate evidence fields, each with status, method and assumptions.

### F5. Claim states overlap
Foundations §6: `UNVERIFIED` (not established) also covers `UNKNOWN` (procedures cannot decide). There is also no state for a search that returns no candidate.
**Proposal:** `UNVERIFIED` = no verification attempted; `UNKNOWN` = attempted, undecided; record search outcome separately (`FOUND`, `NONE_WITHIN_BUDGET`, `ERROR`).

### F6. Exit and success criteria are not measurable
Roadmap "No unresolved ambiguity blocks a minimal prototype" and Charter §9 give no thresholds or named baselines. ADR-0001 itself notes the risk of an endless Phase Zero.
**Proposal for v0 acceptance:** on a frozen, seeded set of polynomials of degree ≤ d, recover 100% exactly given ≥ d+1 distinct exact points; report abstention when points do not determine the degree bound; report runtime and peak memory. Baseline: exact Lagrange/Newton interpolation. This is a calibration milestone, not discovery research.

### F7. Baselines for later symbolic search
SRBench (La Cava et al., arXiv:2107.14351v1, accessed 2026-12-28) compares symbolic regression methods on real and synthetic problems. Evaluate it before designing our own benchmark. Its code and licence were not inspected.

### F8. "Independent verification" needs an operational rule
**Proposal:** the verifier imports no discovery code, receives only the candidate, the claim and its own data, and uses exact arithmetic where possible. The generator never receives verification data.

### F9. Architecture is ahead of evidence
Six shared-core components precede any engine. **Proposal:** build the v0 engine and verifier first; extract a shared core only when a second use justifies it.

### F10. Recorded state is stale
`AI/SHARED_WORKSPACE.md` says the documentation is on a review branch, but PR #1 is merged. ADR-0001 is still "Proposed". No review comments are recorded on PR #1. **Owner decision:** accept, amend or reject ADR-0001; a merge alone should not imply acceptance.

### F11. For a future specification
Do not pass untrusted text to SymPy's `sympify`, which uses `eval`. No licence has been selected (README), which should be settled before outside contributions.

## Reproduction
`python3 docs/reviews/2026-12-28-nonidentifiability.py` (standard library only; run on Python 3.13.18). Output:

```
E1 train ok: True
E1 at x=6: poly= 31  2^(x-1)= 32
E2 max |f-g| on integers -1000..1000: 3.410605131648481e-13
E2 |f(0.5)-g(0.5)|: 1.0
```
The nonzero maximum on integers is floating-point rounding; mathematically sin(πn)=0. These are illustrations of F2, not benchmarks.

## Sources (accessed 2026-12-28)
- Richardson's theorem, secondary source: https://en.wikipedia.org/wiki/Richardson%27s_theorem
- Original (not read by this reviewer): D. Richardson, J. Symbolic Logic, 1968: https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/abs/some-undecidable-problems-involving-elementary-functions-of-a-real-variable/2CF8176EB87D21A9FFC10C4E5D201BA0
- La Cava et al.: https://arxiv.org/abs/2107.14351v1
