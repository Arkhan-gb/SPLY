"""Counterexample checks for POLYNOMIAL_RECOVERY_SPEC_V0 review.
Not an engine or a reference implementation. Standard library only."""
import json, random, re, sys
from fractions import Fraction as F

def interpolate(pts):
    """Ascending coefficients of the interpolant through distinct-x points (Newton)."""
    xs = [x for x, _ in pts]
    c = [F(y) for _, y in pts]
    for j in range(1, len(xs)):
        for i in range(len(xs) - 1, j - 1, -1):
            c[i] = (c[i] - c[i-1]) / (xs[i] - xs[i-j])
    out = [c[-1]]
    for k in range(len(xs) - 2, -1, -1):
        out = [F(0)] + out
        for i in range(len(out) - 1):
            out[i] -= xs[k] * out[i+1]
        out[0] += c[k]
    return out

def ev(p, x):
    r = F(0)
    for a in reversed(p):
        r = r * x + a
    return r

def s(p): return [str(a) for a in p]

c = interpolate([(F(0),F(1,2)),(F(1),F(3,2)),(F(2),F(9,2)),(F(3),F(19,2))])
while len(c) > 1 and c[-1] == 0: c.pop()   # spec 6: trailing zeros are removed
print("C1 canonical ->", s(c), "| spec 6 example shows ['1/2','0','1','0']")

print("C2 x^2 sampled at 0,1 with d=1 ->", s(interpolate([(F(0),F(0)),(F(1),F(1))])), "| x^2 at 2 = 4, candidate at 2 =",
      ev(interpolate([(F(0),F(0)),(F(1),F(1))]), 2))

base = [(F(0),F(0)),(F(1),F(1))]
pert = [(F(0),F(0)),(F(1),F(2))]
print("C3 perturb one y with exactly d+1 points: still fits d=1:", s(interpolate(base)), "->", s(interpolate(pert)))

p1, p2 = [F(0),F(1)], [F(0),F(0),F(1)]
print("C4 insufficiency witness d=2, points (0,0),(1,1):", all(ev(p,x)==y for p in (p1,p2) for x,y in base), s(p1), s(p2))

naive = re.compile(r"^-?\d+(/\d+)?$")
for t in ["\u0663", "1\n", "007", "-0", "2/4", "1/0"]:
    print("C5", ascii(t), "naive-regex match:", bool(naive.match(t)))
for t in ["\u0663", "1_000", " 5 "]:
    print("C5 int(", ascii(t), ") =", int(t))

for label, fn in [("parse", lambda: int("9"*5000)), ("serialize", lambda: str(10**5000)),
                  ("json degree_bound", lambda: json.loads('{"degree_bound": %s}' % ("9"*5000)))]:
    try:
        fn(); print("C6", label, "ok")
    except ValueError as e:
        print("C6", label, "-> ValueError")
print("C6 limit:", sys.get_int_max_str_digits())

# C7: output size growth. Inputs: 32-bit numerators/denominators, seed 0.
rng = random.Random(0)
def rat(): return F(rng.randrange(-2**31, 2**31), rng.randrange(1, 2**31))
for d in (5, 10, 20, 40):
    xs = set()
    while len(xs) < d+1: xs.add(rat())
    p = interpolate([(x, rat()) for x in sorted(xs)])
    print(f"C7 d={d}: max coefficient bits={max(max(a.numerator.bit_length(), a.denominator.bit_length()) for a in p)}")
    try:
        s(p); print(f"C7 d={d}: str() of coefficients ok")
    except ValueError:
        print(f"C7 d={d}: str() of coefficients raises ValueError")
