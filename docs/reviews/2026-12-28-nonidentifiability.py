from fractions import Fraction as F
import math

def lagrange(pts, x):
    s = F(0)
    for i,(xi,yi) in enumerate(pts):
        t = F(yi)
        for j,(xj,_) in enumerate(pts):
            if i!=j: t *= F(x-xj, xi-xj)
        s += t
    return s

pts = [(n, 2**(n-1)) for n in range(1,6)]
print("E1 train ok:", all(lagrange(pts,x)==y for x,y in pts))
print("E1 at x=6: poly=", lagrange(pts,6), " 2^(x-1)=", 2**5)

f = lambda x: x
g = lambda x: x + math.sin(math.pi*x)
print("E2 max |f-g| on integers -1000..1000:", max(abs(f(n)-g(n)) for n in range(-1000,1001)))
print("E2 |f(0.5)-g(0.5)|:", abs(f(0.5)-g(0.5)))
