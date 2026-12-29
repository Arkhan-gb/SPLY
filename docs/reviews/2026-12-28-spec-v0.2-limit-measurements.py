"""Cost of naive exact arithmetic, to inform provisional limits. Not an engine."""
import random, time, sys
sys.set_int_max_str_digits(0)
from fractions import Fraction as F
import pathlib
src=(pathlib.Path(__file__).parent/'2026-12-28-spec-v0-checks.py').read_text()
exec(src[src.index('def interpolate'):src.index('def s(p)')])
def run(d, digits, rows):
    rng=random.Random(0); hi=10**digits
    def rat(): return F(rng.randrange(-hi+1,hi), rng.randrange(1,hi))
    xs=[rat() for _ in range(rows)]
    pts=[(x,rat()) for x in xs[:d+1]]
    t=time.time(); p=interpolate(pts); t1=time.time()-t
    bits=max(max(a.numerator.bit_length(),a.denominator.bit_length()) for a in p)
    # worst case for checking: every remaining row is evaluated (values need not match)
    t=time.time(); n=0
    for x in xs[d+1:]:
        ev(p,x); n+=1
        if time.time()-t>20: break
    per=(time.time()-t)/max(n,1)
    print(f"d={d} digits={digits}: interp {t1:.2f}s, max bits {bits}, eval/row {per:.4f}s, est. {rows} rows {t1+per*(rows-d-1):.1f}s", flush=True)
for d,g,r in [(16,30,200),(32,30,200),(16,100,200),(32,100,1000),(20,40,200),(32,50,200)]:
    run(d,g,r)
