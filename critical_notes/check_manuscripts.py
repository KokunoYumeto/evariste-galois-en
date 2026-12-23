"""Exact checks for the critical notes on Galois's manuscripts (Tannery's print of 1908).
Python 3, standard library only; needs check_groups.py beside it. Written by Claude Opus 5.6 at effort max, 23 December 2026. CC0 1.0.
A substitution of n letters is a tuple g; the letter i goes to g[i]."""
import io, contextlib
from itertools import product, permutations
from fractions import Fraction
from math import gcd
with contextlib.redirect_stdout(io.StringIO()):
    from check_groups import then, generated, is_primitive, is_solvable

inverse = lambda g: tuple(sorted(range(len(g)), key=g.__getitem__))

print("P. 40: functions of m letters with m values")
P = [None, 0, 1, 2, 3, 4]                                   # None stands for infinity
def frac(a, b, c, d, p=5):
    def f(k):
        if k is None: return None if c % p == 0 else a * pow(c, -1, p) % p
        n, m = (a * k + b) % p, (c * k + d) % p
        return None if m == 0 else n * pow(m, -1, p) % p
    return tuple(P.index(f(k)) for k in P)
G = generated([frac(1, 1, 0, 1), frac(2, 0, 0, 1), frac(0, 4, 1, 0)])
print("  k -> (ak+b)/(ck+d) (mod 5) on 6 letters:", len(G), "substitutions, 720 :", len(G), "=", 720 // len(G),
      "values; those that keep one letter:", sorted({sum(g[i] == i for g in G) for i in range(6)}), "(symmetric in five letters would need 60 or 120)")
def subgroups_of_index(m):                                  # subgroups of index m in the symmetric group, from actions on m cosets, m = 5
    S = [tuple(p) for p in permutations(range(m))]; found = set(); size = len(S) // m
    for a in S:
        for b in S:
            H = frozenset(generated([a, b])) if a <= b else frozenset()
            if len(H) == size: found.add(H)
    return found
F = subgroups_of_index(5); print("  5 letters: subgroups of index 5 with two generators:", len(F), "; each keeps one letter in place:", all(any(all(g[i] == i for g in H) for i in range(5)) for H in F))

print("P. 42: the equation x^6+3x^5+6x^4+3x^3+9x+9 = 0 with the roots r+w (r^3 = 2, w^2+w+1 = 0)")
# numbers a + b w + c r + ..., basis r^i w^j, i = 0,1,2, j = 0,1
def mul(x, y):
    z = {}
    for (i, j), a in x.items():
        for (k, l), b in y.items():
            c, u, v = a * b, i + k, j + l
            if u > 2: u -= 3; c *= 2
            for vv, s in ([(v, 1)] if v < 2 else [(0, -1), (1, -1)]): z[u, vv] = z.get((u, vv), 0) + c * s
    return {k: v for k, v in z.items() if v}
def add(*X):
    z = {}
    for x in X:
        for k, v in x.items(): z[k] = z.get(k, 0) + v
    return {k: v for k, v in z.items() if v}
r, w = {(1, 0): 1}, {(0, 1): 1}; one = {(0, 0): 1}; w2 = mul(w, w)
def value(x):
    s, q = {}, one
    for c in (9, 9, 0, 3, 6, 3, 1): s = add(s, {k: c * v for k, v in q.items()}); q = mul(q, x)
    return s
R = {(i, j): add(mul([one, w, w2][i], r), [w, w2][j]) for i in range(3) for j in range(2)}     # w^i r + w^(j+1)
print("  all six are roots:", all(value(x) == {} for x in R.values()), "; different:", len({tuple(sorted(x.items())) for x in R.values()}))
# r is real: the conjugate of w^i r + w^(j+1) is w^(-i) r + w^(2(j+1)).  f changes w^(j+1) into its square and leaves w^i r
print("  f(x) is the conjugate of x for", sum(1 for (i, j) in R if (i, 1 - j) == ((-i) % 3, 1 - j)), "of the 6 roots")

print("P. 48: V = x^2-2, T = x^2-2x-1; letters v1, v2 = +-s; t1, t2 = 1+-s (s^2 = 2)")
val = {0: (0, 1), 1: (0, -1), 2: (1, 1), 3: (1, -1)}        # a + b s
d = lambda g: tuple(val[g[0]][i] - val[g[2]][i] for i in (0, 1))
print("  v1-t1 =", d((0, 1, 2, 3)), " after v1<->v2 alone:", d((1, 0, 2, 3)), " after both exchanges:", d((1, 0, 3, 2)))

print("P. 52: degree 27, substitutions of three indices (mod 3): signs, exchange of the indices, translations")
V = list(product(range(3), repeat=3)); ix = {v: i for i, v in enumerate(V)}
gens = [tuple(ix[(v[0] + 1) % 3, v[1], v[2]] for v in V), tuple(ix[-v[0] % 3, v[1], v[2]] for v in V), tuple(ix[v[1], v[0], v[2]] for v in V), tuple(ix[v[1], v[2], v[0]] for v in V)]
G = generated(gens); two = [g for g in G if g[ix[0, 0, 0]] == ix[0, 0, 0] and g[ix[1, 0, 0]] == ix[1, 0, 0]]
print("  substitutions:", len(G), "; primitive:", is_primitive(gens, 27), "; those that keep (0,0,0) and (1,0,0):", len(two))
def derived_length(G):                                      # solvable: the group is translations . signs . S3
    n = 0
    while len(G) > 1:
        g = list(G); import random; random.seed(1); C = set()
        for _ in range(400): a, b = random.choice(g), random.choice(g); C.add(then(then(inverse(a), inverse(b)), then(a, b)))
        D = generated(list(C)[:40]); n += 1
        if len(D) == len(G): return None
        G = D
    return n
print("  length of the chain of commutator groups:", derived_length(G))

print("P. 53: Lemma I on all pairs K, H of subgroups of the symmetric group of 4 letters")
S4 = [tuple(p) for p in permutations(range(4))]; sub = {frozenset(generated([a, b])) for a in S4 for b in S4}; e = (0, 1, 2, 3); n1 = n2 = bad = 0
for H in sub:
    for K in sub:
        if not K < H and K != H or len(K) == 1: continue
        if all(g in H or not any(k != e and then(then(inverse(g), k), g) in K for k in K) for g in S4):
            m, t, n = len(K), len(H) // len(K), 24 // len(H); n1 += 1
            if (t * n - t) % m: bad += 1
            if (n - 1) % m: n2 += 1; ex = (m, t, n)
print("  cases:", n1, "; tn = t (mod m) fails in", bad, "; n = 1 (mod m) fails in", n2, ("for example m, t, n = %s" % (ex,)) if n2 else "")

print("P. 53, Tannery's note: greatest prime factor of (p^v-p)(p^v-p^2)...(p^v-p^(v-1)) against (p^v-1)/(d(p-1))")
def primes_of(n):
    f, q = set(), 2
    while q * q <= n:
        while n % q == 0: f.add(q); n //= q
        q += 1
    if n > 1: f.add(n)
    return f
fail = []
for p in (2, 3, 5, 7, 11, 13):
    for v in range(2, 9 if p < 5 else 6):
        big = max(set().union(*(primes_of(p ** j - 1) if p ** j > 2 else set() for j in range(1, v)), {p})); d = gcd(v, p - 1)
        if big > Fraction(p ** v - 1, d * (p - 1)): fail.append((p, v))
print("  exceptions (p, v):", fail)

print("Pp. 53-54: the product (p^v-p)...(p^v-p^(v-1)) modulo (p^v-1)/(p-1)")
for p, v in ((2, 2), (2, 3), (3, 3), (2, 5), (3, 5), (5, 3), (2, 4), (2, 6), (3, 4)):
    m = (p ** v - 1) // (p - 1); x = 1
    for j in range(1, v): x = x * (p ** v - p ** j) % m
    print("  p=%d v=%d m=%d: %d" % (p, v, m, x), end=";")
print()

print("P. 56: k -> ak+b (mod 9), a prime to 3: substitutions that keep 0 and 3:", [(a, [a * k % 9 for k in range(9)]) for a in range(9) if a % 3 and a * 3 % 9 == 3])

print("P. 66: the equation in s from the determinant of the three equations of p. 65, tried with whole numbers")
import random; random.seed(7); ok = True
def det(M): return sum(M[0][i] * (M[1][(i + 1) % 3] * M[2][(i + 2) % 3] - M[1][(i + 2) % 3] * M[2][(i + 1) % 3]) for i in range(3))
for _ in range(300):
    A, A1, A2, B, B1, B2, c, c1, c2, s = [Fraction(random.randint(-9, 9), random.randint(1, 5)) for _ in range(10)]
    D = det([[A - s, B2 - s * c2, B1 - s * c1], [B2 - s * c2, A1 - s, B - s * c], [B1 - s * c1, B - s * c, A2 - s]])
    p66 = (A - s) * (B - s * c) ** 2 + (A1 - s) * (B1 - s * c1) ** 2 + (A2 - s) * (B2 - s * c2) ** 2 - (A - s) * (A1 - s) * (A2 - s) - 2 * (B - s * c) * (B1 - s * c1) * (B2 - s * c2)
    dev = (1 - c * c - c1 * c1 - c2 * c2 + 2 * c * c1 * c2) * s ** 3 - s * s * (A * (1 - c * c) + A1 * (1 - c1 * c1) + A2 * (1 - c2 * c2) + 2 * B * (c1 * c2 - c) + 2 * B1 * (c * c2 - c1) + 2 * B2 * (c * c1 - c2)) \
        + s * (A1 * A2 + A * A2 + A * A1 - 2 * A * B * c - 2 * A1 * B1 * c1 - 2 * A2 * B2 * c2 - B * B - B1 * B1 - B2 * B2 + 2 * B1 * B2 * c + 2 * B * B2 * c1 + 2 * B * B1 * c2) + A * B * B + A1 * B1 * B1 + A2 * B2 * B2 - A * A1 * A2 - 2 * B * B1 * B2
    ok &= (p66 == -D) and (dev == p66)
print("  the short form is the determinant with the opposite sign, and the developed form equals it:", ok)
