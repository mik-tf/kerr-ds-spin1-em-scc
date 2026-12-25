#!/usr/bin/env python3
"""Independent mpmath verification for Kerr-de Sitter s = -1 (and s = +1) Teukolsky modes.

Usage: verify_mpmath.py [RESULTS_DIR]   (needs only mpmath; no code is shared with the C programs)

1. Horizons, surface gravities, and one diagnostic point of A(w, lam) and F(w, lam) on the C schedule.
2. Schwarzschild-de Sitter: the s = -1 Teukolsky frequency against a separate Regge-Wheeler integration.
3. Electromagnetic frequencies at a = 1/2, Lambda = 3/50, and s = +1 / s = -1 isospectrality.
4. Winding numbers of F(w, lam(w)) on the rectangle boundary for m = 1, 2, 3 by plain sampling.
5. Every certified 1D segment end point and 2D rectangle sample in RESULTS_DIR against a high-precision mode:
   frequency inside the certified ball, beta inside the certified interval, W_CH nonzero.
A comparison that fails is counted as a violation; the exit status is nonzero if there is any.
"""
import mpmath as mp

mp.mp.dps = 36


def poly_mul(a, b):
    res = [mp.mpc(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            res[i + j] += x * y
    return res


def poly_add(a, b):
    n = max(len(a), len(b))
    res = [mp.mpc(0)] * n
    for i in range(len(a)):
        res[i] += a[i]
    for i in range(len(b)):
        res[i] += b[i]
    return res


def poly_sub(a, b):
    n = max(len(a), len(b))
    res = [mp.mpc(0)] * n
    for i in range(len(a)):
        res[i] += a[i]
    for i in range(len(b)):
        res[i] -= b[i]
    return res


def poly_val(p, x):
    v = mp.mpc(0)
    for c in reversed(p):
        v = v * x + c
    return v


def poly_shift(p, x0, h):
    """Return coefficients of p(x0 + h t) in powers of t."""
    n = len(p) - 1
    b = [mp.mpc(c) for c in p]
    for k in range(n):
        for i in range(n - 1, k - 1, -1):
            b[i] += x0 * b[i + 1]
    hk = mp.mpc(1)
    q = []
    for k in range(n + 1):
        q.append(b[k] * hk)
        hk *= h
    return q


def frob_step(d, e, s, g, rho, delta, ren, N):
    """Frobenius solver matching x d(x) u' = w, x d(x) w' = -s e(x) w - g(x) u at x = 1."""
    d0 = d[0]
    d02 = d0 * d0
    U = [mp.mpc(0)] * (N + 1)
    W = [mp.mpc(0)] * (N + 1)
    U[0] = mp.mpc(1)
    W[0] = d0 * rho
    for n in range(1, N + 1):
        X = mp.mpc(0)
        Y = mp.mpc(0)
        for j in range(1, min(n, len(g) - 1) + 1):
            u = U[n - j]
            w = W[n - j]
            if n == 2 and ren == 2 and j == 2:
                f = 1 - delta
                u = f * u
                w = f * w
            if j < len(d):
                t = d[j] * (rho + n - j)
                X -= t * u
                Y -= (t + s * e[j]) * w
            Y -= g[j] * u
        al = d0 * (rho + n)
        be = d0 * (rho + n + s)
        if (ren == 2 and n <= 2) or (ren == 1 and n == 1):
            q = mp.mpc(1) / (n * d02)
        else:
            q = mp.mpc(1) / (n * d02 * (n - delta))
        U[n] = (be * X + Y) * q
        W[n] = (al * Y - g[0] * X) * q
        if ren == 1 and n == 1:
            # multiply the whole series by (1 - delta); U[1], W[1] lack exactly the factor 1/(1 - delta)
            U[0] *= 1 - delta
            W[0] *= 1 - delta
        if ren == 2 and n == 2:
            f1 = 1 - delta
            f2 = 2 - delta
            F = f1 * f2
            U[0] = F
            W[0] = F * d0 * rho
            U[1] = f2 * U[1]
            W[1] = f2 * W[1]
    return sum(U), sum(W)


def taylor_step(D, E, H, h, u0, w0, N):
    """Taylor step for D(t) u' = v, D(t) v' = -E(t) v - H(t) u from t=0 to t=1, v = h w."""
    U = [mp.mpc(0)] * (N + 1)
    V = [mp.mpc(0)] * (N + 1)
    U[0] = u0
    V[0] = h * w0
    iD = mp.mpc(1) / D[0]
    for n in range(N):
        X = V[n]
        Y = mp.mpc(0)
        q = iD / (n + 1)
        for j in range(1, min(len(D) - 1, n + 1) + 1):
            t = (n + 1 - j) * D[j]
            X -= t * U[n + 1 - j]
            Y -= t * V[n + 1 - j]
        for j in range(0, min(len(E) - 1, n) + 1):
            Y -= E[j] * V[n - j]
        for j in range(0, min(len(H) - 1, n) + 1):
            Y -= H[j] * U[n - j]
        U[n + 1] = q * X
        V[n + 1] = q * Y
    return sum(U), sum(V) / h


class KdSHP:
    def __init__(self, Lam, a, s=-1, m=1):
        self.M = mp.mpf(1)
        self.L2 = mp.mpf(3) / mp.mpf(Lam)
        self.a = mp.mpf(a)
        self.a2 = self.a * self.a
        self.al = self.a2 / self.L2
        self.Xi = 1 + self.al
        self.s = s
        self.m = m
        self.D = [self.a2, -2 * self.M, 1 - self.al, mp.mpf(0), -1 / self.L2]
        self.Dp = [-2 * self.M, 2 * (1 - self.al), mp.mpf(0), -4 / self.L2]
        self.P = [mp.mpf(1), mp.mpf(0), -(1 - self.al), mp.mpf(0), -self.al]
        rts = sorted(mp.polyroots(list(reversed(self.D))), key=lambda z: mp.re(z))
        if len(rts) == 4:
            self.r3, self.rm, self.rp, self.rc = [mp.re(r) for r in rts]
        else:
            # a = 0 Schwarzschild-de Sitter: Delta = r (r - 2 - r^3/L^2)
            self.rm = mp.mpf(0)
            self.r3, self.rp, self.rc = [mp.re(r) for r in rts]
        self.kap = {}
        self.Om = {}
        for nm, r in (("m", self.rm), ("p", self.rp), ("c", self.rc)):
            if r > 0 or self.a > 0:
                self.kap[nm] = abs(poly_val(self.Dp, r)) / (2 * self.Xi * (r * r + self.a2))
                self.Om[nm] = self.a / (r * r + self.a2)
        self.wstar = 2 * self.a / (self.L2 * self.Xi - (self.rm + self.rc) ** 2)

    def angular_A(self, w, lam, N=110):
        s, m, al, Xi, a = self.s, self.m, self.al, self.Xi, self.a
        nu = a * w
        J = [Xi * m, s * (1 - al), mp.mpc(0), 2 * s * al]
        om2 = [mp.mpc(1), mp.mpc(0), mp.mpc(-1)]
        L = [lam, mp.mpc(0), -2 * (1 + 2 * s * s) * al]
        Q = poly_mul(self.P, L)
        c1 = -2 * m * al * Xi * Xi * nu + Xi ** 3 * nu * nu
        Q = poly_add(Q, poly_mul([mp.mpc(0), mp.mpc(0), c1], om2))
        c2 = -2 * s * Xi * Xi * nu
        Q = poly_add(Q, poly_mul([mp.mpc(0), c2], om2))
        Q = poly_sub(Q, poly_mul(J, J))
        e0 = [mp.mpc(0)] * 4
        t1 = poly_shift(self.P, mp.mpc(1), mp.mpc(-1))
        d1 = [-t1[k + 1] for k in range(4)]
        t2 = poly_shift(self.P, mp.mpc(-1), mp.mpc(1))
        d2 = [t2[k + 1] for k in range(4)]
        r1 = mp.mpf(abs(m + s)) / 2
        r2 = mp.mpf(abs(m - s)) / 2
        g1 = poly_shift(Q, mp.mpc(1), mp.mpc(-1))
        g2 = poly_shift(Q, mp.mpc(-1), mp.mpc(1))
        u1, w1 = frob_step(d1, e0, 0, g1, r1, -2 * r1, 0, N)
        u2, w2 = frob_step(d2, e0, 0, g2, r2, -2 * r2, 0, N)
        return u1 * w2 - w1 * u2

    def Gpoly(self, w, lam):
        s, m, a, a2, al, Xi, L2 = self.s, self.m, self.a, self.a2, self.al, self.Xi, self.L2
        K = [Xi * (a2 * w - a * m), mp.mpc(0), Xi * w]
        V = [
            s * (1 - al) - lam + 2 * Xi * Xi * a * m * w - a2 * Xi * Xi * w * w,
            4j * s * Xi * w,
            -2 * (1 + 3 * s + 2 * s * s) / L2,
        ]
        G = poly_mul(K, K)
        G = poly_sub(G, poly_mul([1j * s * c for c in self.Dp], K))
        G = poly_add(G, poly_mul(self.D, V))
        return G

    def radial_F(self, w, lam, N=100, use_ren=True, c_schedule=False):
        s, m, a, a2, Xi = self.s, self.m, self.a, self.a2, self.Xi
        G = self.Gpoly(w, lam)
        if c_schedule:
            # Exact schedule of kds_spin1_cert.c for M=1, Lambda=3/50, a=1/2
            ein = mp.mpf(12118) / 4096
            rmatch = mp.mpf(13375) / 4096
            eout = mp.mpf(20417) / 4096
            nstep_in, nstep_out = 2, 6
        else:
            ein = self.rp + mp.mpf("0.5")
            eout = self.rc - mp.mpf("0.6")
            rmatch = (self.rp + self.rc) / 2
            nstep_in, nstep_out = 6, 6

        # Inner side from r_+
        Kp = Xi * (w * (self.rp ** 2 + a2) - a * m)
        Dpp = poly_val(self.Dp, self.rp)
        rho_in = -s - 1j * Kp / Dpp
        del_in = -s - 2 * rho_in
        hin = ein - self.rp
        tmp = poly_shift(self.D, self.rp, hin)
        din = [tmp[k + 1] / hin for k in range(4)]
        ein_p = poly_shift(self.Dp, self.rp, hin)
        gin = poly_shift(G, self.rp, hin)
        u1, w1 = frob_step(din, ein_p, s, gin, rho_in, del_in, 0, N)
        p = ein
        step_h = (rmatch - ein) / nstep_in
        for _ in range(nstep_in):
            Dloc = poly_shift(self.D, p, step_h)
            Eloc = [s * step_h * c for c in poly_shift(self.Dp, p, step_h)]
            Hloc = [step_h * step_h * c for c in poly_shift(G, p, step_h)]
            u1, w1 = taylor_step(Dloc, Eloc, Hloc, step_h, u1, w1, N)
            p += step_h

        # Outer side from r_c
        Kc = Xi * (w * (self.rc ** 2 + a2) - a * m)
        Dpc = poly_val(self.Dp, self.rc)
        rho_out = 1j * Kc / Dpc
        del_out = -s - 2 * rho_out
        hout = eout - self.rc
        tmp = poly_shift(self.D, self.rc, hout)
        dout = [tmp[k + 1] / hout for k in range(4)]
        eout_p = poly_shift(self.Dp, self.rc, hout)
        gout = poly_shift(G, self.rc, hout)
        ren = 1 if (use_ren and s == -1) else 0
        u2, w2 = frob_step(dout, eout_p, s, gout, rho_out, del_out, ren, N)
        p = eout
        step_h = (rmatch - eout) / nstep_out
        for _ in range(nstep_out):
            Dloc = poly_shift(self.D, p, step_h)
            Eloc = [s * step_h * c for c in poly_shift(self.Dp, p, step_h)]
            Hloc = [step_h * step_h * c for c in poly_shift(G, p, step_h)]
            u2, w2 = taylor_step(Dloc, Eloc, Hloc, step_h, u2, w2, N)
            p += step_h
        return u1 * w2 - w1 * u2

    def solve_lam(self, w, lam0):
        lam = mp.mpc(lam0)
        h = mp.mpf("1e-12")
        for _ in range(20):
            f = self.angular_A(w, lam)
            df = (self.angular_A(w, lam + h) - self.angular_A(w, lam - h)) / (2 * h)
            dl = f / df
            lam -= dl
            if abs(dl) < mp.mpf("1e-28"):
                break
        return lam

    def solve_qnm(self, w0, lam0):
        w = mp.mpc(w0)
        lam = self.solve_lam(w, lam0) if self.a != 0 else mp.mpc(lam0)
        h = mp.mpf("1e-12")
        for _ in range(25):
            if self.a != 0:
                lam = self.solve_lam(w, lam)
            f = self.radial_F(w, lam)
            lp = self.solve_lam(w + h, lam) if self.a != 0 else lam
            lm = self.solve_lam(w - h, lam) if self.a != 0 else lam
            df = (self.radial_F(w + h, lp) - self.radial_F(w - h, lm)) / (2 * h)
            dw = f / df
            w -= dw
            if abs(dw) < mp.mpf("1e-24"):
                break
        if self.a != 0:
            lam = self.solve_lam(w, lam)
        return w, lam


    def beta(self, w):
        return -mp.im(w) / self.kap["m"]

    def wch(self, w, lam, N=200):
        """Coefficient of the nonsmooth solution y^(1 + beta + i sigma) at r_- in the r_+ ingoing solution.
        Both Frobenius solutions have leading coefficient 1 in the variable (r - r_j) / (half gap)."""
        s, a2, Xi = self.s, self.a2, self.Xi
        G = self.Gpoly(w, lam)
        x = (self.rm + self.rp) / 2
        out = []
        for r, ingoing in ((self.rp, True), (self.rm, False)):
            K = Xi * (w * (r * r + a2) - self.a * self.m)
            dp = poly_val(self.Dp, r)
            rho = -s - 1j * K / dp if ingoing else 1j * K / dp
            T = x - r
            tmp = poly_shift(self.D, r, T)
            d = [tmp[k + 1] / T for k in range(4)]
            out.append(frob_step(d, poly_shift(self.Dp, r, T), s, poly_shift(G, r, T), rho, -s - 2 * rho, 0, N))
        (u1, w1), (u2, w2) = out
        return u1 * w2 - w1 * u2


def rw_mode(ell, h, w0, N=420):
    """Regge-Wheeler electromagnetic mode on Schwarzschild-de Sitter: f (f u')' + (w^2 - f l(l+1)/r^2) u = 0."""
    L = ell * (ell + 1)
    # with p = r f = r - 2 - h r^3:  p (r p' - p) u' + r p^2 u'' + (r^3 w^2 - p L) u = 0  (times r^3)
    p = [mp.mpf(-2), mp.mpf(1), mp.mpf(0), -h]
    dp = [mp.mpf(1), mp.mpf(0), -3 * h]
    c1 = poly_mul(p, poly_sub(poly_mul([mp.mpf(0), mp.mpf(1)], dp), p))
    c2 = poly_mul([mp.mpf(0), mp.mpf(1)], poly_mul(p, p))
    roots = sorted(mp.re(z) for z in mp.polyroots(list(reversed(p)), maxsteps=200, extraprec=100))
    rp, rc = roots[1], roots[2]
    x = (rp + rc) / 2

    def side(w, r):
        A, B = poly_shift(c2, r, mp.mpf(1)), poly_shift(c1, r, mp.mpf(1))
        C = poly_shift(poly_sub([mp.mpf(0), mp.mpf(0), mp.mpf(0), w * w], [L * q for q in p]), r, mp.mpf(1))
        fp = poly_val(dp, r) / r                      # f'(r_h)
        rho = -1j * w / fp if r == rp else 1j * w / fp      # e^{-iwt} ingoing at r_+, outgoing at r_c
        u = [mp.mpc(1)]
        ind = lambda q, k: (A[k + 2] * q * (q - 1) if k + 2 < len(A) else 0) + (B[k + 1] * q if k + 1 < len(B) else 0) + (C[k] if k < len(C) else 0)
        for n in range(1, N):
            u.append(-sum(ind(rho + n - k, k) * u[n - k] for k in range(1, min(n, 6) + 1)) / ind(rho + n, 0))
        y = x - r
        v = sum(c * y ** n for n, c in enumerate(u))
        dv = sum((rho + n) * c * y ** (n - 1) for n, c in enumerate(u))
        return v, dv

    def W(w):
        a, b = side(w, rp), side(w, rc)
        return a[0] * b[1] - a[1] * b[0]
    return mp.findroot(W, (w0, w0 * (1 + mp.mpf("1e-4"))), tol=1e-40, maxsteps=30)


VIOL = 0


def check(ok, text):
    global VIOL
    VIOL += 0 if ok else 1
    print(("  ok    " if ok else "  FAIL  ") + text, flush=True)


SEEDS = [(1, 1, "0.2299077", "-0.0627250", "0.897"), (1, 2, "0.377641", "-0.064662", "4.951"),
         (2, 2, "0.433208", "-0.064252", "4.893")]


def winding(m, R, n=48):
    B = KdSHP(mp.mpf(3) / 50, mp.mpf(1) / 2, s=-1, m=m)
    pts = [mp.mpc(-R + 2 * R * k / n, 0) for k in range(n)] + [mp.mpc(R, R * k / n) for k in range(n)]
    pts += [mp.mpc(R - 2 * R * k / n, R) for k in range(n)] + [mp.mpc(-R, R - R * k / n) for k in range(n)]
    ell = m
    lam, tot, prev, big = mp.mpf(ell * (ell + 1) - 1), mp.mpf(0), None, mp.mpf(0)
    for z in pts + pts[:1]:
        lam = B.solve_lam(z, lam)
        f = B.radial_F(z, lam, N=70)
        if prev is not None:
            d = mp.arg(f / prev)
            big = max(big, abs(d))
            tot += d
        prev = f
    return tot / (2 * mp.pi), big


def seg_job(arg):
    """One end point of a certified 1D segment: exact x = r_+, h = 1/50."""
    import re
    name, tag, line, blo, bhi, wlo = arg
    num = re.findall(r"[-+]?0x[0-9a-f.]+p[-+]\d+", line)
    x, wr, wi, lr, li, tau = [mp.mpf(float.fromhex(q)) for q in num[:6]]
    h = mp.mpf(1) / 50
    a = mp.sqrt(2 * x / (1 - h * x * x) - x * x)
    B = KdSHP(3 * h, a, s=-1, m=1)
    w, lam = B.solve_qnm(mp.mpc(wr, wi), mp.mpc(lr, li))
    dw, dl = abs(w - mp.mpc(wr, wi)), abs(lam - mp.mpc(lr, li))
    beta, W = B.beta(w), abs(B.wch(w, lam))
    ok = abs(B.rp - x) < mp.mpf("1e-25") and dw <= tau and dl <= tau and mp.mpf(blo) < beta < mp.mpf(bhi) and W > 0
    return ok, (f"{name} {tag}: x={mp.nstr(x, 12)} a={mp.nstr(a, 12)} |dw|={mp.nstr(dw, 3)} |dlam|={mp.nstr(dl, 3)} "
                f"<= tau={mp.nstr(tau, 3)}, beta={mp.nstr(beta, 12)}, |W_CH|={mp.nstr(W, 6)}")


def rect_job(arg):
    name, x, h, w0, l0, blo, bhi = arg
    a = mp.sqrt(2 * x / (1 - h * x * x) - x * x)
    B = KdSHP(3 * h, a, s=-1, m=1)
    w, lam = B.solve_qnm(w0, l0)
    b, W = B.beta(w), abs(B.wch(w, lam))
    return (mp.mpf(blo) < b < mp.mpf(bhi) and W > 0,
            f"{name}: a={mp.nstr(a, 12)} Lambda={mp.nstr(3 * h, 12)} beta={mp.nstr(b, 14)} |W_CH|={mp.nstr(W, 6)}")


def main():
    import glob
    import os
    import re
    import sys
    from multiprocessing import Pool
    res = sys.argv[1] if len(sys.argv) > 1 else None
    Lam = mp.mpf(3) / 50
    half = mp.mpf(1) / 2
    B1 = KdSHP(Lam, half)
    print("=== 1. Geometry and diagnostic point (a = 1/2, Lambda = 3/50) ===")
    print("  r_-, r_+, r_c =", ", ".join(mp.nstr(q, 25) for q in (B1.rm, B1.rp, B1.rc)))
    print("  kappa_-, kappa_+, kappa_c =", ", ".join(mp.nstr(B1.kap[k], 20) for k in "mpc"), " omega_* =", mp.nstr(B1.wstar, 20))
    Bd = KdSHP(Lam, half, m=2)
    A = Bd.angular_A(mp.mpc("0.1", "0.05"), mp.mpc(5))
    F = Bd.radial_F(mp.mpc("0.1", "0.05"), mp.mpc(5), c_schedule=True)
    e = mp.mpf("1e-9")
    check(mp.mpf("0.007513544706") - e < mp.re(A) < mp.mpf("0.007513544762") + e and mp.mpf("-0.007179128925") - e < mp.im(A) < mp.mpf("-0.007179128872") + e, f"A = {mp.nstr(A, 18)} in the C enclosure")
    check(mp.mpf("-674.020525") < mp.re(F) < mp.mpf("-674.02052") and mp.mpf("195.1187991") < mp.im(F) < mp.mpf("195.1188006"), f"F = {mp.nstr(F, 18)} in the C enclosure")
    print("=== 2. Schwarzschild-de Sitter, Lambda = 3/50, s = -1 against Regge-Wheeler ===")
    for ell, g in ((1, mp.mpc("0.2", "-0.07")), (2, mp.mpc("0.37", "-0.07"))):
        B0 = KdSHP(Lam, mp.mpf(0), s=-1, m=0)
        w = rw_mode(ell, mp.mpf(1) / 50, g)
        wt, _ = B0.solve_qnm(w * (1 + mp.mpf("1e-4")), ell * (ell + 1) - 1)
        check(abs(w - wt) < mp.mpf("1e-20"), f"l={ell}: Teukolsky {mp.nstr(wt, 22)}  difference {mp.nstr(abs(w - wt), 3)}")
    print("=== 3. Electromagnetic frequencies at a = 1/2, Lambda = 3/50 ===")
    for m, ell, a, b, l0 in SEEDS:
        Bm = KdSHP(Lam, half, s=-1, m=m)
        w, lam = Bm.solve_qnm(mp.mpc(a, b), mp.mpf(l0))
        Bp = KdSHP(Lam, half, s=1, m=m)
        lp = Bp.solve_lam(w, lam)          # with this form of the angular equation lam is the same for s and -s
        Fz, Fr = abs(Bp.radial_F(w, lp, use_ren=False)), abs(Bp.radial_F(w * mp.mpf("1.01"), lp, use_ren=False))
        check(Fz < mp.mpf("1e-15") * Fr, f"(m,l)=({m},{ell}): w={mp.nstr(w, 20)} lam={mp.nstr(lam, 16)} beta={mp.nstr(Bm.beta(w), 14)}; s=+1 ratio {mp.nstr(Fz / Fr, 3)}")
    print("=== 4. Sampled winding numbers on the rectangle boundary ===")
    with Pool(4) as pool:
        Rs = {1: 65, 2: 129, 3: 193}
        for (m, R), (W, big) in zip(Rs.items(), pool.starmap(winding, [(m, mp.mpf(R) / 1024) for m, R in Rs.items()])):
            check(abs(W) < mp.mpf("1e-20") and big < 1, f"m={m}: R={mp.nstr(mp.mpf(R) / 1024, 12)} winding {mp.nstr(W, 4)}, largest argument step {mp.nstr(big, 4)}")
        if res:
            print("=== 5. Certified outputs against high-precision modes ===")
            jobs = []
            for fn in sorted(glob.glob(os.path.join(res, "O2_1d_s[0-9][0-9].txt"))):
                t = open(fn).read()
                c = re.search(r"CERTIFIED .*?: ([\d.e-]+) < beta_EM\(a\) < ([\d.e-]+), \|W_CH\(a\)\| > ([\d.e-]+)", t)
                for tag in ("START", "END"):
                    ln = re.search(r"^%s .*$" % tag, t, re.M).group(0)
                    jobs.append((os.path.basename(fn)[6:9], tag, ln, c.group(1), c.group(2), c.group(3)))
            check(len(jobs) == 56, f"{len(jobs)} segment end points found")
            for ok, text in pool.imap(seg_job, jobs):
                check(ok, text)
            rj = []
            here = os.path.dirname(os.path.abspath(__file__))
            for ln in open(os.path.join(here, "jobs.txt")):
                q = ln.split()
                if len(q) > 2 and q[0] == "2d" and q[1].startswith("R"):
                    kv = dict(z.split("=") for z in q[2:])
                    t = open(os.path.join(res, f"O2_2d_{q[1]}.txt")).read()
                    c = re.search(r"([\d.e-]+) < beta_EM\([^)]*\) < ([\d.e-]+)", t)
                    sd = [mp.mpf(z) for z in kv["seed"].split(",")]
                    x0, h0, dx, dh, gam = [mp.mpf(kv[k]) for k in ("x0", "h0", "dx", "dh", "gam")]
                    for ts, ss in ((0, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                        # stay inside the certified Cartesian rectangle, a little inside the sheared patch
                        th, sh = ts * mp.mpf("0.1"), ss * mp.mpf("0.5")
                        rj.append((f"{q[1]} t={mp.nstr(th, 2)} s={mp.nstr(sh, 2)}", x0 + dx * th + gam * dh * sh, h0 + dh * sh, mp.mpc(sd[0], sd[1]), mp.mpc(sd[2], sd[3]), c.group(1), c.group(2)))
            for ok, text in pool.imap(rect_job, rj):
                check(ok, text)
    print(f"{VIOL} violations")
    sys.exit(1 if VIOL else 0)


if __name__ == "__main__":
    main()
