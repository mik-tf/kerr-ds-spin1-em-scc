#!/usr/bin/env python3
"""Exact symbolic proof of the electromagnetic Hertz potential identities on Kerr-de Sitter.

Everything is computed in the outgoing chart (u, r, z, phi_o), z = cos(theta), on functions
psi = e^{-i w u + i m phi_o} q(z) f(r, z), q = sqrt((1-z^2)(1+h a^2 z^2)), where f is an ARBITRARY
smooth function represented by its jet {(i, j): coefficient of d_r^i d_z^j f}.  Because w and m are
free symbols, an identity of coefficients is an identity of linear differential operators.
Coefficients are exact rational functions over Q(i) in (r, z, a, h, w, m), in units M = 1: no floating point.

  H1  [l, m], [mbar, m], [n, l] give 2 beta_NP + tau, and d_r gives rho_NP.
  H2  Hertz operator:  A_b = -l_b (delta + 2 beta + tau) psi + m_b (d_r + rho) psi satisfies
        div F[A]^b = k div( (T psi / Sigma) (l^a m^b - l^b m^a) ),   T = s = -1 Teukolsky operator,
      so T psi = 0 implies that A solves the source-free Maxwell equations.
  H3  F[A](l, m) = 0 and F[A](l, mbar) = c d_r^2 psi, both for arbitrary psi: hence the real
      potential Re A has phi_0 = (c'/2) d_r^2 conj(psi).
  H4  F[A] of a pure gauge field vanishes; the stationary Coulomb/magnetic potentials
      Q r (dt - a sin^2 dphi)/Sigma and its dual solve Maxwell and have phi_0 = phi_2 = 0.
"""
import sys
from sympy import QQ_I, QQ
from sympy.polys.rings import ring

ok = True


def check(name, cond, info=""):
    global ok
    ok = ok and bool(cond)
    print(f"[{'PASS' if cond else 'FAIL'}] {name}" + (f": {info}" if info else ""), flush=True)


Rg, *gens = ring("r z a h w m", QQ_I)        # units M = 1
PRIME = 2305843009213693921       # a prime = 1 mod 4 (only a hint for cancellation)
ROOT = next(x for x in (pow(t, (PRIME - 1) // 4, PRIME) for t in range(2, 50)) if x * x % PRIME == PRIME - 1)


def ev(p, pt):                     # value of a polynomial mod PRIME, i -> ROOT
    tot = 0
    for mon, co in p.terms():
        v = (int(co.x.numerator) * pow(int(co.x.denominator), -1, PRIME)
             + ROOT * int(co.y.numerator) * pow(int(co.y.denominator), -1, PRIME)) % PRIME
        for e, x in zip(mon, pt):
            if e:
                v = v * pow(x, e, PRIME) % PRIME
        tot += v
    return tot % PRIME


def _basis():
    r, z, a, h, w, m = gens
    i = Rg(QQ_I(0, 1))
    RR = r**2 + a**2
    fac = [RR * (1 - h * r**2) - 2 * r, r + i * a * z, r - i * a * z, 1 - z**2, 1 + h * a**2 * z**2, 1 + h * a**2]
    inv = lambda x: pow(x, -1, PRIME)
    r0, z0, a0, h0, w0, m0 = 912345677, 4445556667, 77123451, 31337133, 998877, 5544331
    R0 = r0 * r0 + a0 * a0
    pts = [(r0, z0, a0, (1 - 2 * r0 * inv(R0)) * inv(r0 * r0) % PRIME, w0, m0),
           (-ROOT * a0 * z0 % PRIME, z0, a0, h0, w0, m0), (ROOT * a0 * z0 % PRIME, z0, a0, h0, w0, m0),
           (r0, 1, a0, h0, w0, m0), (r0, z0, a0, -inv(a0 * a0 * z0 * z0) % PRIME, w0, m0),
           (r0, z0, a0, -inv(a0 * a0) % PRIME, w0, m0)]
    assert all(ev(f, p) == 0 for f, p in zip(fac, pts))
    return fac, pts


FAC, PTS = _basis()                # Delta, r + i a z, r - i a z, 1 - z^2, Delta_theta, Xi
NF = len(FAC)
DF = [{x: f.diff(gens[x]) for x in (0, 1)} for f in FAC]


class K:
    """p * prod FAC[k]^e[k]: exact element of Q(i)[r,z,a,h,w,m] localised at the factors FAC."""
    __slots__ = ("p", "e")

    def __init__(self, p, e=None):
        self.p = p if hasattr(p, "ring") else Rg(p)
        self.e = e or (0,) * NF

    def reduce(self):
        if not self.p:
            return K(0)
        p, e = self.p, list(self.e)
        for k in range(NF):
            while e[k] < 0 and ev(p, PTS[k]) == 0:
                qu, rem = divmod(p, FAC[k])
                if rem:
                    break
                p = qu
                e[k] += 1
        return K(p, tuple(e))

    def __add__(self, o):
        o = o if isinstance(o, K) else K(o)
        if not self.p:
            return o
        if not o.p:
            return self
        e = tuple(map(min, self.e, o.e))
        x, y = self.p, o.p
        for k in range(NF):
            if self.e[k] > e[k]:
                x = x * FAC[k] ** (self.e[k] - e[k])
            if o.e[k] > e[k]:
                y = y * FAC[k] ** (o.e[k] - e[k])
        return K(x + y, e).reduce()

    __radd__ = __add__

    def __neg__(self):
        return K(-self.p, self.e)

    def __sub__(self, o):
        return self + (-(o if isinstance(o, K) else K(o)))

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        o = o if isinstance(o, K) else K(o)
        if not self.p or not o.p:
            return K(0)
        return K(self.p * o.p, tuple(x + y for x, y in zip(self.e, o.e)))

    __rmul__ = __mul__

    def inv(self):                 # units only: constant times a product of the factors
        p, e = self.p, [-x for x in self.e]
        for k in range(NF):
            while p and not p.is_ground and ev(p, PTS[k]) == 0:
                qu, rem = divmod(p, FAC[k])
                if rem:
                    break
                p = qu
                e[k] -= 1
        if not p.is_ground or not p:
            raise ZeroDivisionError("not a unit")
        return K(Rg(QQ_I(1, 0) / p.LC), tuple(e))

    def __truediv__(self, o):
        return self * (o if isinstance(o, K) else K(o)).inv()

    def __rtruediv__(self, o):
        return K(o) * self.inv()

    def __pow__(self, n):
        return K(self.p**n, tuple(n * x for x in self.e)) if n >= 0 else (self**-n).inv()

    def __eq__(self, o):
        return not (self - o).p

    def diff(self, x):             # x = 0: d_r, x = 1: d_z
        t = K(self.p.diff(gens[x]), self.e)
        for k in range(NF):
            if self.e[k] and DF[k][x]:
                e = list(self.e)
                e[k] -= 1
                t = t + K(self.p * DF[k][x] * self.e[k], tuple(e))
        return t.reduce()

    def regular(self):             # no pole at Delta = 0
        return self.reduce().e[0] >= 0

    def const(self):               # value if constant, else None
        u = self.reduce()
        for k in range(NF):
            if u.e[k] > 0:
                u = K(u.p * FAC[k] ** u.e[k], tuple(0 if j == k else x for j, x in enumerate(u.e)))
        return u.p.LC if u.p and u.p.is_ground and not any(u.e) else None


r, z, a, h, w, m = (K(x) for x in gens)
i = K(QQ_I(0, 1))
one, zero = K(1), K(0)
half = K(QQ_I(QQ(1, 2), 0))
Xi = 1 + h * a**2
RR = r**2 + a**2
D = RR * (1 - h * r**2) - 2 * r
s2 = 1 - z**2
Dt = 1 + h * a**2 * z**2
q2 = s2 * Dt                       # q^2
Sg = r**2 + a**2 * z**2
sqrtg = Sg / Xi**2                 # |det g|^{1/2} in (t, r, z, phi) and in the charts
dr = lambda f: f.diff(0)
dz = lambda f: f.diff(1)

# ---- metric in (t, r, z, phi), then pulled back to (u, r, z, phi_o):  dt = du + b dr, dphi = dphi_o + c dr
b, c = Xi * RR / D, Xi * a / D
e1 = [one, zero, zero, -a * s2]
e2 = [a, zero, zero, -RR]
gBL = [[-D / (Sg * Xi**2) * e1[x] * e1[y] + Dt * s2 / (Sg * Xi**2) * e2[x] * e2[y] for y in range(4)] for x in range(4)]
gBL[1][1] += Sg / D
gBL[2][2] += Sg / q2               # rho^2 dtheta^2 / Dt = rho^2 dz^2 / (s2 Dt)
J = [[one, b, zero, zero], [zero, one, zero, zero], [zero, zero, one, zero], [zero, c, zero, one]]
g = [[sum((J[p][x] * gBL[p][k] * J[k][y] for p in range(4) for k in range(4) if J[p][x] != 0 and J[k][y] != 0), zero)
      for y in range(4)] for x in range(4)]
# ---- Kinnersley tetrad in the outgoing chart; q*sqrt(2)*m and mbar are rational: m = mh/(sqrt2 q)
toOut = lambda v: [v[0] - b * v[1], v[1], v[2], v[3] - c * v[1]]
l = toOut([b, one, zero, c])
n = toOut([half * Xi * RR / Sg, -half * D / Sg, zero, half * Xi * a / Sg])
zp, zm = r + i * a * z, r - i * a * z
mh = [x / zp for x in (i * Xi * a * s2, zero, -q2, i * Xi)]     # d_theta = -sin d_z
mb = [x / zm for x in (-i * Xi * a * s2, zero, -q2, -i * Xi)]
dot = lambda x, y: sum((g[p][k] * x[p] * y[k] for p in range(4) for k in range(4)), zero)
check("tetrad: l = d_r in the outgoing chart", l == [zero, one, zero, zero])
check("tetrad: l.l = n.n = m.m = l.m = n.m = 0, l.n = -1, m.mbar = 1",
      dot(l, l) == dot(n, n) == dot(mh, mh) == dot(l, mh) == dot(n, mh) == zero
      and dot(l, n) == -one and dot(mh, mb) == 2 * q2)
# inverse metric from the tetrad
gi = [[-l[x] * n[y] - n[x] * l[y] + (mh[x] * mb[y] + mb[x] * mh[y]) / (2 * q2) for y in range(4)] for x in range(4)]
check("inverse metric from the tetrad", all(sum((gi[x][k] * g[k][y] for k in range(4)), zero) == (one if x == y else zero)
                                            for x in range(4) for y in range(4)))
check("no Delta in the outgoing metric or its inverse at Delta = 0 (smooth across H_c^+ and CH_R^+)",
      all(e.regular() for row in g + gi for e in row))


# ---- H1: commutators. X^a d_a with coefficients depending on (r, z); m = mh/(sqrt2 q), q q' = (q^2)'/2
def bracket(X, Y):
    return [X[1] * dr(Y[k]) + X[2] * dz(Y[k]) - Y[1] * dr(X[k]) - Y[2] * dz(X[k]) for k in range(4)]


lq = half * dz(q2) / q2            # q'/q
B1 = bracket(l, mh)                # sqrt2 q [l, m]
# [mbar, m] * 2 q^2 = bracket(mb, mh) - (mb^z lq) mh + (mh^z lq) mb
B2 = bracket(mb, mh)
B2 = [B2[k] - mb[2] * lq * mh[k] + mh[2] * lq * mb[k] for k in range(4)]
B3 = bracket(n, l)
X1h = dot(B1, n)                   # -(coefficient of l in [l, m]) = alpha* + beta - pi*, times sqrt2 q
X2h = dot(B2, mh) / (2 * q2)       # coefficient of mbar in [mbar, m] = beta - alpha*, times sqrt2 q
X3h = -dot(B3, mh)                 # -(coefficient of mbar in [n, l]) = tau + pi*, times sqrt2 q
ph = X1h + X2h + X3h               # sqrt2 q (2 beta + tau)
rho = -1 / zm
check("rho_NP = -1/(r - i a z) from [l, m] = conj(rho) m, and alpha* + beta = pi*",
      dot(B1, mb) / (2 * q2) == -1 / zp and dot(B1, n) == zero and rho == -1 / zm)


# ---- jets
class Jet:
    __slots__ = ("d",)

    def __init__(self, d):
        self.d = {k: v for k, v in ((k, v.reduce()) for k, v in d.items()) if v != 0}

    def __add__(self, o):
        d = dict(self.d)
        for k, v in o.d.items():
            d[k] = d.get(k, zero) + v
        return Jet(d)

    def scale(self, c0):
        return Jet({k: c0 * v for k, v in self.d.items()})

    def __sub__(self, o):
        return self + o.scale(-one)

    def D(self, x):                # derivative along coordinate x of  e^{-iwu+im phi} * (jet)
        if x == 0:
            return self.scale(-i * w)
        if x == 3:
            return self.scale(i * m)
        d = {}
        for (p, k), v in self.d.items():
            dv = dr(v) if x == 1 else dz(v)
            d[(p, k)] = d.get((p, k), zero) + dv
            key = (p + 1, k) if x == 1 else (p, k + 1)
            d[key] = d.get(key, zero) + v
        return Jet(d)


jsum = lambda js: __import__("functools").reduce(lambda x, y: x + y, js, Jet({}))
along = lambda X, j: jsum(j.D(x).scale(X[x]) for x in range(4) if X[x] != 0)
f = Jet({(0, 0): one})             # psi = q f

# ---- Hertz potential.  sqrt2 (delta + 2 beta + tau)(q f) = mh(f) + f (mh^z q'/q + ph);  m_b q = mh_b/sqrt2
low = lambda X: [sum((g[x][y] * X[y] for y in range(4)), zero) for x in range(4)]
l_, mh_, n_, mb_ = low(l), low(mh), low(n), low(mb)
P1 = along(mh, f) + f.scale(mh[2] * lq + ph)
P2 = f.D(1) + f.scale(rho)
A = [P1.scale(-l_[x]) + P2.scale(mh_[x]) for x in range(4)]          # = sqrt2 A_b


def F_of(A):
    return [[A[y].D(x) - A[x].D(y) for y in range(4)] for x in range(4)]


def div(Fup):                      # nabla_a F^{ab}, F^{ab} antisymmetric
    return [jsum(Fup[x][y].scale(sqrtg).D(x) for x in range(4)).scale(1 / sqrtg) for y in range(4)]


def raise2(F):
    half_ = [[jsum(F[p][y].scale(gi[x][p]) for p in range(4) if gi[x][p] != 0) for y in range(4)] for x in range(4)]
    return [[jsum(half_[x][p].scale(gi[y][p]) for p in range(4) if gi[y][p] != 0) for y in range(4)] for x in range(4)]


F = F_of(A)
contr = lambda F, X, Y: jsum(F[x][y].scale(X[x] * Y[y]) for x in range(4) for y in range(4) if X[x] * Y[y] != 0)

# ---- s = -1 Teukolsky operator (Casals-Teixeira da Costa normalisation) acting on psi, in the outgoing chart
s = K(-1)
al = h * a**2
nu = a * w
KK = Xi * (w * RR - a * m)
V0 = 4 * i * s * w * Xi * r - 2 * h * (1 + 3 * s + 2 * s**2) * r**2 + s * (1 - al) + 2 * Xi**2 * a * m * w - a**2 * Xi**2 * w**2
# the BL-radial derivative of R e^{-iwt+im phi} is d_r + i K/Delta in the outgoing chart
dR = lambda j: j.D(1) + j.scale(i * KK / D)
Rad = dR(dR(f)).scale(D) + dR(f).scale((s + 1) * dr(D)) + f.scale((KK**2 - i * s * KK * dr(D)) / D + V0)
# angular part: (P S')' + (Q/P) S with S = q f and lam removed; q f' -> f' + lq f
dA = lambda j: j.D(2) + j.scale(lq)
JJ = Xi * m + s * z * (Xi - 2 * al * s2)
Q = -2 * al * (1 + 2 * s**2) * z**2 * q2 + s2 * z**2 * (-2 * al * Xi**2 * m * nu + Xi**3 * nu**2) - 2 * s * nu * Xi**2 * z * s2 - JJ**2
Ang = dA(dA(f).scale(q2)) + f.scale(Q / q2)
T = Rad + Ang                      # lam cancels: radial has -lam, angular has +lam
check("Teukolsky operator is regular at Delta = 0 in the outgoing chart",
      all(v.regular() for v in T.d.values()))

# ---- H2
E = div(raise2(F))
W = [[T.scale((l[x] * mh[y] - l[y] * mh[x]) / Sg) for y in range(4)] for x in range(4)]
G = div(W)
k = None
for y in range(4):
    for key, v in G[y].d.items():
        if k is None and key in E[y].d:
            try:
                k = E[y].d[key] / v
            except ZeroDivisionError:
                pass
print("constant k =", k and k.const())
check("H2  div F[A_psi] = k div((T psi/Sigma) l^m) for arbitrary psi, k a nonzero constant",
      k is not None and k.const() is not None
      and all(not (E[y] - G[y].scale(k)).d for y in range(4)))
# ---- H3
Flm, Flb = contr(F, l, mh), contr(F, l, mb)
check("H3a F[A_psi](l, m) = 0 for arbitrary psi", not Flm.d)
cst = Flb.d.get((2, 0), zero) / q2
print("F[A](l, mbar) = c d_r^2 psi with c =", (cst * half).const(), " (sqrt2 normalisations included)")
check("H3b F[A_psi](l, mbar) = c d_r^2 psi for arbitrary psi, c a nonzero constant",
      set(Flb.d) == {(2, 0)} and cst.const() is not None)
# ---- H4
gaug = [f.D(x) for x in range(4)]
check("H4a pure gauge fields have F = 0", all(not e.d for row in F_of(gaug) for e in row))


def drop(js):                      # time independent axisymmetric f = 1
    out = []
    for e in js:
        v = e.d.get((0, 0), zero)
        out.append(v)
    return out


def static_F(Av):                  # A_b(r, z), stationary and axisymmetric
    dd = [lambda e: zero, dr, dz, lambda e: zero]
    return [[dd[x](Av[y]) - dd[y](Av[x]) for y in range(4)] for x in range(4)]


e1o = [sum((J[p][x] * e1[p] for p in range(4)), zero) for x in range(4)]
e2o = [sum((J[p][x] * e2[p] for p in range(4)), zero) for x in range(4)]
Ael = [r * x / Sg for x in e1o]
Amg = [z * x / Sg for x in e2o]
for nm, Av in (("electric", Ael), ("magnetic", Amg)):
    Fs = static_F(Av)
    up = [[sum((gi[x][p] * gi[y][t] * Fs[p][t] for p in range(4) for t in range(4)), zero) for y in range(4)] for x in range(4)]
    dv = [dr(sqrtg * up[1][y]) + dz(sqrtg * up[2][y]) for y in range(4)]
    cc = lambda X, Y: sum((Fs[x][y] * X[x] * Y[y] for x in range(4) for y in range(4)), zero)
    phi1 = half * (cc(l, n) + cc(mb, mh) / (2 * q2))
    check(f"H4b stationary {nm} charge field solves Maxwell with phi_0 = phi_2 = 0, phi_1 smooth at Delta = 0",
          all(x == 0 for x in dv) and cc(l, mh) == 0 and cc(mb, n) == 0 and phi1.regular() and phi1 != 0, "phi_1 (r - i a z)^2 / Xi = " + str((phi1 * zm**2 / Xi).const()))
print("ALL PASS" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
