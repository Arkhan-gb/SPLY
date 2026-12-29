# Certificate, verifier, and rational-growth audit

- Date: 2026-12-29
- Base: `main` at `efb3542e2fd33b5f2dcd3b17eddc19f40f999171`
- Specification: `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md`, v0.2, unchanged
- Status: research note for adversarial review; no normative decision
- Scope: exact arithmetic bounds under v0.2 input limits; certificate selection; verifier fault model
- Implementation status: no production parser, solver, or verifier implemented

## 1. Executive findings

1. A determinant argument gives a conservative upper bound of 28,949 bits for each reduced numerator and denominator of a uniquely recovered polynomial coefficient, under the v0.2 limits.
2. For the `TWO_SOLUTIONS` construction with fewer than 17 distinct x-values, the corresponding conservative bound is 27,262 bits for the second polynomial's coefficient numerators; the denominator bound is no larger.
3. For one explicit Newton implementation, useful intermediate bounds can also be derived. They are algorithm-specific, not universal:
   - divided-difference recurrence temporary: below 58,100 bits using a uniform coarse bound;
   - Newton basis coefficients: below 1,616 bits;
   - a product of a divided difference and a basis coefficient: below 30,565 bits;
   - a deliberately naive sum of up to 17 such rational terms: below 519,610 bits;
   - Horner evaluation of a recovered polynomial at an admitted rational x: below 493,749 bits.
4. The previously circulated 59,515-bit estimate for Newton expansion/summation is not established by the argument available at the time. Distinct rational denominators can multiply during summation. This note replaces that estimate with the looser, explicitly justified 519,610-bit bound for naive accumulation.
5. The v0.2 certificate rules have one genuine selection ambiguity for multiple conflicting x-groups. A deterministic producer rule can resolve it without requiring the verifier to trust the producer's reconstruction algorithm.
6. “Separate file” is not a sufficient definition of verifier independence. The project should specify a fault model and dependency boundaries.

No limit value in v0.2 is changed or recommended for immediate change.

## 2. Determinant bound for rational interpolation

### 2.1 Input magnitude

Under v0.2, every input rational is reduced and each numerator/denominator has at most 30 decimal digits. Thus, for each input coordinate,

\[
x_i=a_i/b_i,\quad y_i=c_i/e_i,\qquad
|a_i|,b_i,|c_i|,e_i < 10^{30}<2^{100}.
\]

Denominators are positive.

### 2.2 Clearing denominators

Take s distinct observations, where 1 <= s <= 17, and interpolate the unique polynomial of degree at most s-1. Its Vandermonde system has rows

\[
\sum_{k=0}^{s-1} A_k(a_i/b_i)^k=c_i/e_i.
\]

Multiply row i by e_i b_i^(s-1). The integer matrix entries and right-hand-side entries become

\[
M_{ik}=e_i a_i^k b_i^{s-1-k},\qquad
r_i=c_i b_i^{s-1}.
\]

Every such integer has absolute value below

\[
2^{100s}.
\]

By the determinant expansion, for any s-by-s matrix whose entries have absolute value below 2^(100s),

\[
|\det M| < s!\,2^{100s^2}.
\]

The same bound applies to every Cramer numerator determinant, because replacing one column by r does not change the entry bound. Therefore each reduced coefficient numerator and denominator is bounded by the corresponding determinant magnitudes.

Define

\[
K_s=100s^2+\lceil\log_2(s!)\rceil.
\]

Then every coefficient numerator and denominator has bit length at most K_s. In particular:

- K_17 = 28,949, since ceil(log2(17!)) = 49.
- K_16 = 25,645, since ceil(log2(16!)) = 45.

This is a conservative bound, not a prediction of typical coefficient size. The argument applies to any selected set of s distinct input points.

### 2.3 Unique recovery

For RECOVERED with degree bound d <= 16, the polynomial is uniquely determined by d+1 selected points. Apply the preceding result with s=d+1 <=17. The largest bound occurs at s=17:

\[
\operatorname{bits}(\text{coefficient numerator or denominator})
\le 28,949.
\]

The result also applies to a lower-degree polynomial represented with trailing zeros removed.

### 2.4 TWO_SOLUTIONS certificate

For INSUFFICIENT_DATA, let m <= d <=16 be the number of distinct x-values. The first certificate polynomial is the interpolant through those m points (zero when m=0). For m>=1, its coefficient numerators and denominators are bounded by K_m <= K_16 =25,645.

The second polynomial is

\[
q(x)=p(x)+Q(x),\qquad Q(x)=\prod_{i=1}^{m}(x-x_i).
\]

For any coefficient of Q, use the common denominator B=product(b_i). Then B<2^(100m). Its numerator is a signed sum of at most 2^m products, each below 2^(100m), so its magnitude is below 2^(100m+m). At m=16, the numerator is below 2^1616 and denominator below 2^1600.

Adding a coefficient of p and Q gives a numerator below

\[
2^{\max(25,645+1,600,\;1,616+25,645)+1}
=2^{27,262},
\]

and a denominator below 2^27,245. Thus 27,262 bits is a conservative bound for the second certificate polynomial. The m=0 case is smaller.

This proves an output-size bound for the specified certificate construction, not for arbitrary pairs of valid polynomials.

## 3. Algorithm-specific intermediate bounds for Newton

The following bounds assume:
- exact rational arithmetic;
- reduction to lowest terms after each rational operation;
- the Newton divided-difference algorithm on at most 17 distinct admitted points;
- the explicit polynomial expansion and evaluation steps described below.

They do not apply automatically to other algorithms, symbolic representations, or arbitrary libraries.

### 3.1 Divided-difference table entries

A divided difference of order j on j+1 distinct nodes is the leading coefficient of the unique interpolating polynomial of degree at most j on those nodes. Section 2 therefore bounds each reduced table entry by K_(j+1), and hence by 28,949 bits.

### 3.2 One recurrence operation before reduction

For rationals u/v and w/z whose numerator and denominator magnitudes are below 2^K, the unreduced subtraction numerator uz-wv has magnitude below 2^(2K+1), and denominator vz is below 2^(2K).

An admitted difference x_b-x_a has numerator magnitude below 2^201 and denominator below 2^200. Dividing the subtraction by this difference multiplies by its reciprocal. With the uniform K=28,949 bound, both temporary numerator and denominator are below 2^(58,100). This is a coarse upper bound; using K_16 for the final recurrence level tightens it.

### 3.3 Newton basis coefficients

For P_k(x)=product_(i<k)(x-x_i), each coefficient is an elementary symmetric sum of at most 2^k products. Put the terms over the common denominator product_(i<k) b_i. Both each numerator term and the common denominator are bounded by 2^(100k), and there are at most 2^k terms.

Consequently, every reduced coefficient numerator is below 2^(101k), and every denominator below 2^(100k). At k=16 these are below 2^1616 and 2^1600 respectively.

### 3.4 Multiplying a Newton coefficient by a basis coefficient

A divided difference has numerator and denominator below 2^28,949. A basis coefficient has numerator below 2^1616 and denominator below 2^1600. Their product therefore has numerator below 2^30,565 and denominator below 2^30,549. The uniform bound 30,565 bits covers both.

### 3.5 Summing up to 17 terms

A rational sum cannot be bounded by the size of one summand. In the deliberately conservative case, put up to 17 terms over the product of their denominators. Each term numerator and denominator is below 2^30,565. The common denominator is below

\[
2^{17\cdot30,565}=2^{519,605}.
\]

The sum numerator is below 17 times 2^519,605, hence below 2^519,610. This gives a safe coarse bound of 519,610 bits for naive accumulation of one expanded coefficient.

This is the key correction to the earlier 59,515-bit estimate. The latter did not account for denominator multiplication and must not be relied upon.

### 3.6 Horner evaluation

Suppose the final polynomial coefficient numerators and denominators are each below 2^K, with K=28,949, and the evaluation x numerator and denominator are below 2^100.

If the current Horner accumulator has numerator and denominator below 2^N, multiplication by x gives components below 2^(N+100). Adding a coefficient gives a numerator below 2^(N+100+K+1) and denominator below 2^(N+100+K). Starting with N=K and performing at most 16 steps gives

\[
N\le K+16(K+101)=17K+1,616=493,749.
\]

This is a worst-case coarse bound for this exact evaluation structure, not an empirical observation.

## 4. Certificate selection and canonicality

### 4.1 CONFLICT

The current v0.2 text chooses the first row and lowest-index differing row within a conflicting x-group, but does not say which group wins if several groups conflict.

Proposed deterministic producer rule:

1. Scan input rows in increasing index k.
2. For each row, compare its y with the y of the first earlier row having the same exact x.
3. At the first differing y, emit [i,k], where i is that first earlier row.
4. Stop.

This selects the conflict with the smallest second index k. Because a row has only one x-coordinate, there cannot be a tie at the same k.

The verifier can independently check that the emitted pair has valid indices, equal x, and different y. Whether it must additionally enforce this canonical pair, rather than accept any valid conflict pair, is an owner-level output-contract decision.

### 4.2 DEGREE_VIOLATION

The producer rule should state the exact order:
- first d+1 distinct x rows, each represented by its first occurrence in input order;
- followed by the first later distinct row whose y does not match the candidate;
- the certificate list order is the divided-difference node order.

Define the exact recurrence for ordered certificate rows:

\[
D[i,0]=y_i,\qquad
D[i,j]=\frac{D[i+1,j-1]-D[i,j-1]}{x_{i+j}-x_i}.
\]

The certificate is valid when the final order-(d+1) divided difference is nonzero. All operations are exact rational operations. The recurrence, index range, and row-order rule must be normative if this is the chosen certificate format.

### 4.3 TWO_SOLUTIONS

The construction is already mathematically specified: interpolate the m distinct rows (zero if m=0), then add product_i(x-x_i). The spec should say whether this exact construction is the required canonical output or merely one acceptable certificate. The verifier only needs to establish that both supplied polynomials are distinct, have degree <=d, and fit all rows if semantic certificate validity is the goal.

### 4.4 Determinism policy

A useful distinction is:
- **Producer determinism:** the same implementation and configuration produce the same selected rows, certificate, and serialization for identical input.
- **Cross-implementation canonicality:** all conforming implementations produce byte-identical certificates.

The current text appears to require the former, but does not unambiguously require the latter. The owner should decide rather than letting implementation details decide accidentally.

## 5. Independent verifier: proposed fault model

A verifier in a separate source file can still share the same defect through parsers, normalization, arithmetic helpers, or certificate-generation logic. Independence should be specified in terms of common-mode failure.

Suggested minimum boundary:

| Component | Proposed policy | Reason |
|---|---|---|
| Raw input parsing | Separate implementation or independently tested parser path | Catch grammar, duplicate-key, and numeric-token errors |
| Rational normalization | Separate verifier logic; no import from solver | Catch sign, gcd, and canonicalization defects |
| Reconstruction | Verifier must not call or import solver | Avoid trusting candidate-generation logic |
| RECOVERED check | Independently parse coefficient vector and evaluate every original row exactly | Simple semantic check, distinct from reconstruction |
| CONFLICT check | Directly compare the two referenced input rows | Does not need solver state |
| TWO_SOLUTIONS check | Independently evaluate both supplied polynomials on every row and compare vectors | Certificate validity is directly checkable |
| DEGREE_VIOLATION check | Use an independently implemented exact rank/determinant check, or a separately implemented divided-difference recurrence | Reduce shared algorithmic failure |
| Big-integer runtime | Explicitly part of trusted computing base | Full independence from arithmetic primitives is generally unrealistic in one runtime |

The verifier should reject extra/missing fields and inconsistent metadata as v0.2 already requires. A failed verifier means the proposed result is not accepted; it does not prove the opposite mathematical status.

A stronger assurance tier could use a second language/runtime for the verifier, but that is a cost/benefit decision and should not be assumed necessary for Phase Zero.

## 6. Decisions still required from the owner

No decisions are made by this research note. Before v0.3, the owner should decide:

1. Whether certificate output must be canonical across implementations or only deterministic per implementation.
2. The canonical conflict-pair selection rule.
3. The exact degree-violation recurrence and certificate row order.
4. The allowed code-sharing boundary and trusted computing base for the verifier.
5. Whether a Newton implementation's temporary rational arithmetic limit should be normative, or whether only externally observable resource outcomes should be normative.

## 7. Explicit non-claims

- No production code was implemented or modified.
- No parser or verifier was executed.
- The bounds are mathematical upper bounds under the stated input limits and the explicitly described algorithms; they are not measurements.
- The intermediate bounds do not prove a memory or wall-clock bound.
- No MAX_OUTPUT_BITS change is proposed.
- The 59,515-bit expansion/summation estimate is superseded and must not be reused.
- No v0.2 normative text was changed.
- The implementation gate remains CLOSED.

## 8. Requested adversarial review

Review the determinant clearing step, Cramer bounds, TWO_SOLUTIONS addition bound, Newton recurrence temporary bound, naive rational-sum bound, and Horner recurrence independently. Try to construct a counterexample to each inequality. Separately review the certificate-selection and verifier-boundary proposals. Return corrections and missing assumptions only; do not edit v0.2 or implement the solver.
