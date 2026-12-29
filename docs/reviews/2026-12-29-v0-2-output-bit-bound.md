# Conservative output-coefficient bit bound for spec v0.2

- Date: 2026-12-29
- Baseline: `main` at `efb3542e2fd33b5f2dcd3b17eddc19f40f999171`.
- Scope: mathematical analysis of the proposed output limit only.
- Status: coordinator derivation for adversarial review; not an owner decision and not a change to v0.2.
- Relevant specification constraints: `MAX_DEGREE_BOUND = 16`, `MAX_DIGITS = 30`, and `MAX_OUTPUT_BITS = 200,000` (§3.3).

## Result

Under the v0.2 input constraints, a conservative Lagrange-formula bound gives:

- `RECOVERED` polynomial coefficient numerator and denominator bit lengths below **56,377 bits**.
- `TWO_SOLUTIONS` certificate-vector coefficient numerator and denominator bit lengths below **51,461 bits**.

Therefore, **200,000 bits is not reached by a mathematically correct output under the current declared input domain**, if the derivation and interpretation of the input limits are accepted. This does not bound every intermediate representation of every possible implementation.

This is a bound, not a measurement. It is not a proof about arbitrary future changes to degree, digit, or row limits.

## Assumptions

Let (B=2^{100}). Every canonical input rational (a/b) has (|a|<10^{30}<B) and (1le b<10^{30}<B), because the decimal numerator and denominator each have at most 30 digits. The maximum degree is 16. All arithmetic is exact over (mathbb Q).

For a recovered polynomial, the specification interpolates exactly (n=d+1le17) distinct points. Extra observations are only checked against that candidate and do not change its coefficients.

## Bound for RECOVERED

Write the (i)-th input point as (x_i=a_i/b_i), (y_i=c_i/e_i). For distinct (x_i,x_j), define

[
Delta_{ij}=a_i b_j-a_j b_i.
]

Since each factor is smaller than (B),

[
|Delta_{ij}|<2B^2=2^{201}.
]

The (i)-th Lagrange term is

[
T_i(X)=rac{c_i}{e_i}
prod_{j
e i}rac{X-x_j}{x_i-x_j}
=
rac{c_i b_i^d}{e_iprod_{j
e i}Delta_{ij}}
prod_{j
e i}(b_jX-a_j).
]

For any one coefficient of the product of (d) linear factors, there are at most (2^d) summands, each with magnitude below (B^d). Thus that coefficient has magnitude below

[
2^d B^d=2^{101d}.
]

The additional factor (b_i^d) contributes below (B^d=2^{100d}), and (c_i/e_i) contributes below (B) to both numerator and denominator. Each coefficient of each individual (T_i), before reduction, can therefore be represented with numerator and denominator below

[
2^{201d+100}.
]

At (d=16), this is below (2^{3316}).

There are at most 17 Lagrange terms. Adding 17 fractions by the conservative common-denominator product bound gives denominator below

[
2^{17cdot3316}=2^{56372}
]

and numerator below

[
17cdot2^{17cdot3316}<2^{56377}.
]

Reduction by a greatest common divisor cannot increase either integer. Hence every output coefficient numerator and denominator is below (2^{56377}), so its bit length is at most 56,377 bits.

## Bound for TWO_SOLUTIONS

Here the number (m) of distinct observations satisfies (mle dle16).

The first vector is the interpolant through the (m) distinct observations. Repeating the same Lagrange bound with at most 16 points gives a conservative numerator bound below (2^{49844}) and denominator below (2^{49844}) for each coefficient.

The second vector is the first polynomial plus

[
Q(X)=prod_{i=1}^{m}(X-x_i)
=rac{prod_{i=1}^{m}(b_iX-a_i)}{prod_{i=1}^{m}b_i}.
]

Each coefficient of (Q) has numerator below (2^{101m}le2^{1616}) and denominator below (2^{100m}le2^{1600}).

Adding the first and second polynomial coefficient fractions using the product-denominator bound gives a numerator below (2^{51461}) and denominator below (2^{51444}). Thus 51,461 bits is a conservative bound for either integer in the second vector as well. The (m=0) construction (zero and one) is smaller.

## What this does and does not establish

Established conditionally by the derivation:

- The declared 200,000-bit output limit is much larger than the conservative output-coefficient bound implied by current degree and rational-literal limits.
- The concern that the output cap might be too small is not supported for the current domain by this bound.
- The cap may be redundant as a mathematical-result limit, though it could still serve as defensive output validation.

Not established:

- A bound on temporary numerator/denominator growth for a particular Newton, Lagrange, or Gaussian-elimination implementation.
- Peak memory, allocation overhead, wall-clock time, or parser behavior.
- Bounds after any future change to `MAX_DEGREE_BOUND`, `MAX_DIGITS`, or output schema.
- Formal verification by an independent reviewer.

## Recommendation for review, not an owner decision

Do not change `MAX_OUTPUT_BITS` yet. Ask an independent reviewer to check the algebra and the exact bit-count inequalities. If accepted, record the cap as a defensive output guard and separately specify intermediate-growth and operational resource controls. The latter remain open regardless of this output bound.
