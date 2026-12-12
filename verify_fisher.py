# -*- coding: utf-8 -*-
"""用纯整数运算核验费舍尔信息的反例。运行 python3 verify_fisher.py。
Certify a strict Fisher-information comparison with integer interval arithmetic.

X1, X2 independently follow (N(0,1)+N(0,1000))/2, with variance parameters.
I(s) is the location Fisher information of sqrt(1-s) X1 + sqrt(s) X2.
The program proves I(1/50)<0.14 and I(1/2)>0.155. No floating point or imports
outside the Python standard library. The general proof is in Fisher-Weights.pdf.
"""
from math import isqrt
from functools import lru_cache

D = 10**48                # represent an interval by two integers divided by D
H = 100                   # grid spacing 1/H
R = 100                   # integrate up to R, bound the remaining tail
N = 32
K = 2**N


def up(a, b):
    """Ceiling of a/b, a >= 0, b > 0."""
    return (a + b - 1) // b


@lru_cache(maxsize=None)
def inv_sd(m):
    # v=m/50. Find floor(D/sqrt(v)) exactly.
    return isqrt((50*D*D)//m)


def neg_exp(a, b):
    # e^(-z) in [(1-z/K)^K, (1+z/K)^(-K)], z=a/b, 0<=z<K.
    d = b*K
    if not (0 <= a < d):
        raise ArithmeticError("invalid exponential bracket")
    lo, hi = D*(d-a)//d, up(D*d, d+a)
    for _ in range(N):
        lo, hi = lo*lo//D, up(hi*hi, D)
    return lo, hi


def ab(j, variances):
    # For x=j/H compute endpoints for A=sum exp(-x²/2v)/sqrt(v),
    # B=sum exp(-x²/2v)/(v sqrt(v)), omitting common factors.
    al = ah = bl = bh = 0
    for m in variances:
        sl = inv_sd(m)
        el, eh = neg_exp(25*j*j, H*H*m)
        l, h = sl*el//D, up((sl+1)*eh, D)
        al += l
        ah += h
        bl += 50*l//m
        bh += up(50*h, m)
    if al <= 0:
        raise ArithmeticError("insufficient precision")
    return al, ah, bl, bh


def certify(k):
    # s=k/50. All four variances are listed in units of 1/50.
    vv = (50, 50 + 999*k, 50 + 999*(50-k), 50000)
    a, A, b, B = ab(0, vv)
    lower = upper = 0
    for j in range(1, R*H+1):
        c, C, d, E = ab(j, vv)
        # A(x), B(x) decrease on x>=0. Integrate the factor x² exactly.
        w = j**3-(j-1)**3
        lower += w*(d*d//A)
        upper += w*up(B*B, c)
        a, A, b, B = c, C, d, E
    # Since f=A/(4 sqrt(2 pi)), I=(1/(2 sqrt(2 pi))) integral_0^inf x² B²/A dx.
    # 3.14 < pi < 22/7 implies 0.398 < 1/sqrt(2 pi) < 0.400.
    # Outside [-R,R], Cauchy-Schwarz and E[Z^4]=3 give I_tail <= 3/R².
    den = 2*1000*3*H**3*D
    lo = (398*lower*10**6)//den
    hi = up(400*upper*10**6, den) + up(3*10**6, R**2)
    return lo, hi


def decimal_string(i):
    return str(i//10**6) + "." + str(i % 10**6).zfill(6)


if __name__ == "__main__":
    small, equal = certify(1), certify(25)
    for label, (lo, hi) in [("1/50", small), ("1/2", equal)]:
        print(decimal_string(lo), "<= I(" + label + ") <=", decimal_string(hi))
    if not (small[1] < 140000 and equal[0] > 155000):
        raise ArithmeticError("bounds do not certify the claimed gap")
    print("Certified with integer arithmetic: I(1/50) < 0.140 < 0.155 < I(1/2).")
