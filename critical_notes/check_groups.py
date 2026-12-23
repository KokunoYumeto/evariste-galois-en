"""Exact checks for the statements about groups in the critical notes on Galois (print of 1897).
Python 3, standard library only. Written by Claude Opus 5.6 at effort max, 22 and 23 December 2026. CC0 1.0.
A substitution of n letters is a tuple g; the letter i goes to g[i]."""
from itertools import product, combinations

INF = "oo"

def then(a, b):
    return tuple(b[i] for i in a)                      # first a, then b

def generated(gens):
    one = tuple(range(len(gens[0]))); G = {one}; new = [one]
    while new:
        nxt = []
        for g in new:
            for s in gens:
                x = then(g, s)
                if x not in G: G.add(x); nxt.append(x)
        new = nxt
    return G

def is_primitive(gens, n):
    """transitive, and every system of associated letters that contains 0 and j is everything"""
    if {g[0] for g in generated(gens)} != set(range(n)): return False
    for j in range(1, n):
        root = list(range(n))
        def f(x):
            while root[x] != x: x = root[x]
            return x
        todo = [(0, j)]
        while todo:
            a, b = todo.pop(); a, b = f(a), f(b)
            if a == b: continue
            root[a] = b
            for x in range(n):                          # images of joined letters are joined
                for g in gens: todo.append((g[x], g[f(x)]))
            todo = [(u, v) for u, v in todo if f(u) != f(v)]
        if len({f(x) for x in range(n)}) > 1: return False
    return True

def is_solvable(G):
    while len(G) > 1:
        inv = {g: tuple(sorted(range(len(g)), key=g.__getitem__)) for g in G}
        comm = {then(then(inv[a], inv[b]), then(a, b)) for a in G for b in G}
        D = generated(list(comm))
        if len(D) == len(G): return False
        G = D
    return True

def times(a, b, modulus, degree):                       # product in the field with 2^degree elements
    r = 0
    for i in range(degree):
        if b >> i & 1: r ^= a << i
    for i in range(2 * degree - 2, degree - 1, -1):
        if r >> i & 1: r ^= modulus << (i - degree)
    return r

print("P. 11: k -> a k^(2^r) + b in the field with 8 elements")
gens = [tuple(x ^ 1 for x in range(8)), tuple(times(2, x, 0b1011, 3) for x in range(8)), tuple(times(x, x, 0b1011, 3) for x in range(8))]
G = generated(gens)
print("  permutations", len(G), "| primitive", is_primitive(gens, 8), "| solvable", is_solvable(G), "| leaving 0 and 1 in place", sum(g[0] == 0 and g[1] == 1 for g in G))

def exceptions(p, nu):                                  # prime powers q dividing (p^nu-1)/(p-1) with (...)/q * nu = p (mod q)
    N = (p**nu - 1) // (p - 1); out = []
    for q in range(2, N + 1):
        if N % q: continue
        a = next(d for d in range(2, q + 1) if q % d == 0); t = q
        while t % a == 0: t //= a
        if t == 1 and (N // q * nu - p) % q == 0: out.append(q)
    return out
print("  divisors that make an exception:", {p**nu: exceptions(p, nu) for p, nu in ((2, 2), (2, 3), (2, 4))})

print("P. 22: (k,l) -> (ak+b, cl+d) and (al+b, ck+d) mod p")
for p in (5, 7):
    r = next(g for g in range(2, p) if len({pow(g, e, p) for e in range(p - 1)}) == p - 1)   # a primitive root
    ix = lambda k, l: k % p * p + l % p
    L = [(k, l) for k in range(p) for l in range(p)]
    gens = [tuple(ix(k + 1, l) for k, l in L), tuple(ix(r * k, l) for k, l in L), tuple(ix(l, k) for k, l in L)]
    G = generated(gens)
    print(f"  p={p}: permutations {len(G)} = 2p^2(p-1)^2 {len(G) == 2 * p * p * (p - 1)**2} | primitive {is_primitive(gens, p * p)} | 2p^2(p^2-1) is a multiple {2 * p * p * (p * p - 1) % len(G) == 0}")

def fractional(p):                                      # substitutions (ak+b)/(ck+d) with ad-bc = 1 (mod p)
    pts = list(range(p)) + [INF]; ix = {x: i for i, x in enumerate(pts)}; G = set()
    for a, b, c, d in product(range(p), repeat=4):
        if (a * d - b * c) % p != 1: continue
        def f(k):
            n, m = (a, c) if k == INF else ((a * k + b) % p, (c * k + d) % p)
            return INF if m == 0 else n * pow(m, -1, p) % p
        G.add(tuple(ix[f(x)] for x in pts))
    return G, ix
print("P. 29: substitutions that permute the pairs of associated letters")
for p, upper, lower in ((7, [INF, 1, 2, 4], [0, 3, 6, 5]), (11, [INF, 1, 3, 4, 5, 9], [0, 2, 6, 8, 10, 7])):
    G, ix = fractional(p); pairs = {frozenset((ix[a], ix[b])) for a, b in zip(upper, lower)}
    n = sum({frozenset(g[x] for x in q) for q in pairs} == pairs for g in G)
    print(f"  p={p}: {n} of {len(G)}, number of arrangements {len(G) // n}")

print("P. 60: when k -> m + N/(k-m) and k -> n + N/(k-n) commute")
for p in (3, 5, 7, 11, 13):
    pts = list(range(p)) + [INF]
    def T(m, N):
        def f(k):
            if k == INF: return m
            return INF if (k - m) % p == 0 else (m + N * pow(k - m, -1, p)) % p
        return f
    ok = all(all(T(m, N)(T(n, N)(k)) == T(n, N)(T(m, N)(k)) for k in pts) == ((m - n)**2 % p == 2 * N % p) for N in range(1, p) for m, n in combinations(range(p), 2))
    print(f"  p={p}: exactly when (m-n)^2 = 2N: {ok} | N for which all of them commute:", [N for N in range(1, p) if all((m - n)**2 % p == 2 * N % p for m, n in combinations(range(p), 2))])

print("P. 6: the continued fraction of the square root of 8")
a, b, d, out = 0, 1, 8, []                              # x = (a + sqrt d)/b; the period begins when x > 1 and its conjugate lies between 0 and -1
for step in range(5):
    q = (a + 2) // b                                    # 2 is the whole part of the square root of 8
    out.append((q, a * a < d and (a - b)**2 < d < (a + b)**2)); a = q * b - a; b = (d - a * a) // b
print("  terms and whether the period can begin there:", out)

print("P. 12: 2w^8 + 2(1-w)^8 = 1, degrees of the irreducible factors modulo primes")
def trim(f):
    while f and f[-1] == 0: f.pop()
    return f
def remainder(f, g, p):
    f = f[:]; inv = pow(g[-1], -1, p)
    while len(f) >= len(g):
        c = f[-1] * inv % p
        for i in range(len(g)): f[len(f) - len(g) + i] = (f[len(f) - len(g) + i] - c * g[i]) % p
        trim(f)
    return f
def product_mod(f, g, m, p):
    r = [0] * max(1, len(f) + len(g) - 1)
    for i, x in enumerate(f):
        for j, y in enumerate(g): r[i + j] = (r[i + j] + x * y) % p
    return remainder(trim(r), m, p)
def common(f, g, p):
    while g: f, g = g, remainder(f, g, p)
    inv = pow(f[-1], -1, p); return [x * inv % p for x in f]
def factor_degrees(f, p):
    """degrees of the irreducible factors of f modulo p; f must have no multiple root modulo p"""
    g = trim([x % p for x in f]); n = len(g) - 1; h = [0, 1]; roots = {}
    assert n == len(f) - 1 and len(common(g, trim([i * x % p for i, x in enumerate(g)][1:]), p)) == 1
    for k in range(1, n + 1):                           # number of roots in the field with p^k elements
        r, base, e = [1], h, p
        while e:
            if e & 1: r = product_mod(r, base, g, p)
            base = product_mod(base, base, g, p); e >>= 1
        h = r; t = h + [0] * (2 - len(h)); t[1] = (t[1] - 1) % p; t = trim(t); roots[k] = len(common(g, t, p)) - 1 if t else n
    out = []
    for k in range(1, n + 1):
        out += [k] * ((roots[k] - sum(d for d in out if k % d == 0)) // k)
    return out
F = [1, -16, 56, -112, 140, -112, 56, -16, 4]           # 2w^8 + 2(1-w)^8 - 1, lowest power first
print("  17:", factor_degrees(F, 17), "| 31:", factor_degrees(F, 31), "(the square root of 2 exists modulo both)")
primes = [p for p in range(5, 1500) if p != 7 and all(p % q for q in range(2, int(p**.5) + 1))]   # modulo 7 there is a multiple root
print("  all patterns:", sorted({tuple(factor_degrees(F, p)) for p in primes}))
print("  patterns when the square root of -1 exists:", sorted({tuple(factor_degrees(F, p)) for p in primes if p % 4 == 1}))

print("P. 31: number of linear substitutions of 2n indices, and of those that keep the bilinear form up to a factor")
for n, p in ((1, 3), (1, 5), (2, 3)):
    A = 1
    for i in range(2 * n): A *= p**(2 * n) - p**i
    B = (p - 1) * p**(n * n)
    for i in range(1, n + 1): B *= p**(2 * i) - 1
    print(f"  n={n}, p={p}: {A} and {B}")
print("  counted for n=1, p=3:", sum((a * d - b * c) % 3 != 0 for a, b, c, d in product(range(3), repeat=4)))

print("P. 52: nine letters in a square")
ix = lambda k, l: k % 3 * 3 + l % 3
L = [(k, l) for k in range(3) for l in range(3)]
rows = [tuple(ix(k + 1, l) for k, l in L), tuple(ix(-k, l) for k, l in L), tuple(ix(k, l + 1) for k, l in L), tuple(ix(k, -l) for k, l in L)]
exchange = tuple(ix(l, k) for k, l in L); G, H = generated(rows + [exchange]), generated(rows)
def system(S): return all(set(S) == {g[x] for x in S} or not set(S) & {g[x] for x in S} for g in H)
print("  G:", len(G), "| primitive", is_primitive(rows + [exchange], 9), "| solvable", is_solvable(G), "| H:", len(H), "| systems of three letters of H that contain (0,0):", [[L[x] for x in (0, i, j)] for i, j in combinations(range(1, 9), 2) if system((0, i, j))])

print("P. 55: the group of p. 22 for p = 5")
p = 5; ix = lambda k, l: k % p * p + l % p; L = [(k, l) for k in range(p) for l in range(p)]
half = [tuple(ix(k + 1, l) for k, l in L), tuple(ix(2 * k, l) for k, l in L), tuple(ix(k, l + 1) for k, l in L), tuple(ix(k, 2 * l) for k, l in L)]
G, H = generated(half + [tuple(ix(l, k) for k, l in L)]), generated(half)
print("  primitive", is_primitive(half + [tuple(ix(l, k) for k, l in L)], 25), "| divided into", len(G) // len(H), "groups H | letters moved by the substitutions that keep (0,0):", sorted({sum(g[x] != x for x in range(25)) for g in G if g[0] == 0}))
