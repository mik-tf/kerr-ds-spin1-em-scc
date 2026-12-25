#!/usr/bin/env python3
"""Draw the paper and intro figures from the certifier outputs.

Usage: make_figures.py RESULTS_DIR PAPER_DIR
The spin-1 numbers are read from RESULTS_DIR/O2_1d_s??.txt and O2_2d_R*.txt.
The scalar and spin-2 comparison rows are the published certified enclosures
of the two companion papers, copied below.
"""
import glob
import os
import re
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

BLUE, TEAL, ORANGE, RED, GREY = "#1f5fa8", "#137a63", "#d9730d", "#b3261e", "#5c626e"
LBLUE, LORANGE = "#cfe0f3", "#fce2c4"
plt.rcParams.update({"font.size": 10.5, "font.family": "DejaVu Sans", "mathtext.fontset": "cm",
                     "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 240})
PATCH = re.compile(r"a=\[([\d.]+),([\d.]+)\]\s+beta in \[([\d.e-]+),([\d.e-]+)\]\s+\|W_CH\|>([\d.e+-]+)")
CERT = re.compile(r"real a in \[([\d.]+), ([\d.]+)\]: ([\d.e-]+) < beta_EM\(a\) < ([\d.e-]+), \|W_CH\(a\)\| > ([\d.e-]+)")
RECT = re.compile(r"in \[([\d.]+), ([\d.]+)\] x \[([\d.]+), ([\d.]+)\]:\s+([\d.e-]+) < beta_EM\([^)]*\) < ([\d.e-]+)")

# scalar field, m = 2, l = 2, Lambda M^2 = 3/50 (companion paper, certified table, 14 of its rows)
SCALAR = [(0.257024, 0.281407, 0.00464, 0.00564), (0.281405, 0.324362, 0.00563, 0.00765),
          (0.324361, 0.395360, 0.00764, 0.01187), (0.395359, 0.454023, 0.01185, 0.01634),
          (0.454022, 0.504654, 0.01632, 0.02109), (0.504653, 0.626424, 0.02107, 0.03717),
          (0.626423, 0.719715, 0.03714, 0.05640), (0.719714, 0.771212, 0.05637, 0.07130),
          (0.771211, 0.816004, 0.07125, 0.08808), (0.816003, 0.855085, 0.08803, 0.10706),
          (0.855084, 0.889149, 0.10701, 0.12854), (0.889148, 0.918703, 0.12849, 0.15288),
          (0.918702, 0.944120, 0.15283, 0.18056), (0.944119, 0.965679, 0.18048, 0.21207)]
# gravitational field, s = -2, m = 2, l = 2, Lambda M^2 = 3/50 (companion paper, certified table)
GRAV = [(0.05148640814, 0.1130413938, 0.0001671952177, 0.0008110268886), (0.1130413947, 0.1989327806, 0.0008108644065, 0.002560324667),
        (0.1989327821, 0.2570249206, 0.002559045935, 0.004361049144), (0.2570249226, 0.3037085194, 0.004358025746, 0.00621460643),
        (0.3037085217, 0.3436615671, 0.006210351212, 0.008123680921), (0.3436615697, 0.3790157179, 0.008118174798, 0.01009028487),
        (0.3790157207, 0.4109570467, 0.01008437322, 0.01211355646), (0.4109570498, 0.4402266916, 0.01210935802, 0.01420070948),
        (0.4402266949, 0.4673247288, 0.01419642501, 0.01635293416), (0.4673247323, 0.4926076064, 0.01634717571, 0.01856709464),
        (0.4926076101, 0.5163400917, 0.01856292134, 0.02085093041), (0.5163400956, 0.538725281, 0.02084674739, 0.02320507712),
        (0.5387252851, 0.5599230363, 0.02320165027, 0.0256307022), (0.5599230405, 0.5701177759, 0.02562676217, 0.02687305741),
        (0.5701177801, 0.5800618796, 0.02686747401, 0.02813080743), (0.5800618839, 0.5992469784, 0.02812690724, 0.03071005742),
        (0.5992469828, 0.6085097513, 0.03070506182, 0.03202847361), (0.6085097559, 0.6175656871, 0.03202347689, 0.03336730578),
        (0.6175656917, 0.6220188634, 0.03336265209, 0.03404263415), (0.622018868, 0.6264235692, 0.03404049285, 0.03472612782)]


def boxes(ax, rows, face, edge, label=None, z=2):
    for i, (a0, a1, b0, b1) in enumerate(rows):
        ax.add_patch(Rectangle((a0, b0), a1 - a0, b1 - b0, facecolor=face, edgecolor=edge, lw=0.9, zorder=z, label=label if i == 0 else None))


def save(fig, path):
    fig.savefig(path, bbox_inches="tight", metadata={"Software": None})
    plt.close(fig)


def main(res, out):
    seg, pat = [], []
    for fn in sorted(glob.glob(os.path.join(res, "O2_1d_s[0-9][0-9].txt"))):
        t = open(fn).read()
        seg.append([float(v) for v in CERT.search(t).groups()])
        pat.append([[float(v) for v in q] for q in PATCH.findall(t)])
    assert len(seg) == 28 and all(pat), "28 certified segments expected"
    rows = [tuple(s[:4]) for s in seg]
    F, G = os.path.join(out, "figures"), os.path.join(out, "intro", "figures")

    # 1. beta boxes and |W| floors along the slice
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.6, 4.1))
    boxes(a1, rows, LBLUE, BLUE)
    a1.axhline(0.5, color=RED, lw=1.4, ls="--")
    a1.text(0.03, 0.47, r"$\beta=1/2$: threshold for $\phi_0\in L^2_{\rm loc}$", color=RED, va="top", fontsize=9.5)
    a1.set(xlim=(0, 1), ylim=(0, 0.54), xlabel=r"$a/M$", ylabel=r"$\beta_{\rm EM}(a)$", title=r"(a) certified $\beta_{\rm EM}$ on 28 segments")
    ins = a1.inset_axes([0.12, 0.42, 0.45, 0.36])
    boxes(ins, rows, LBLUE, BLUE)
    ins.set(xlim=(0.04, 0.52), ylim=(0, 0.0215))
    ins.tick_params(labelsize=8)
    for i, ps in enumerate(pat):
        for q in ps:
            a2.plot([q[0], q[1]], [q[4], q[4]], color=BLUE if i % 2 == 0 else ORANGE, lw=2.4, solid_capstyle="butt")
    a2.set_yscale("log")
    a2.set(xlim=(0, 1), xlabel=r"$a/M$", ylabel=r"certified lower bound for $|W_{\rm CH}|$", title=r"(b) $|W_{\rm CH}|$ stays away from zero")
    a2.text(0.03, 0.05, "colour alternates\nfrom segment to segment", transform=a2.transAxes, fontsize=9, color=GREY)
    fig.tight_layout()
    save(fig, os.path.join(F, "beta_w_scc.png"))

    # 2. rectangles (all four certified rectangles: R1, R2, R2s, R3)
    here = os.path.dirname(os.path.abspath(__file__))
    kvs = {}
    for ln in open(os.path.join(here, "jobs.txt")):
        q = ln.split()
        if len(q) > 2 and q[0] == "2d" and q[1] in ("R1", "R2", "R2s", "R3"):
            kvs[q[1]] = {k: float(v) for k, v in (z.split("=") for z in q[2:]) if k != "seed"}
    order = [("R1", r"R_1"), ("R2", r"R_2"), ("R2s", r"R_{2s}"), ("R3", r"R_3")]
    fig, axs = plt.subplots(2, 2, figsize=(10.2, 6.2))
    for idx, (ax, (nm, lab)) in enumerate(zip(axs.ravel(), order)):
        kv = kvs[nm]
        c = [float(v) for v in RECT.search(open(os.path.join(res, f"O2_2d_{nm}.txt")).read()).groups()]
        u = np.linspace(-1, 1, 81)
        o = np.ones_like(u)
        T, S = np.concatenate([u, o, -u, -o]), np.concatenate([-o, u, o, -u])
        h = kv["h0"] + kv["dh"] * S
        x = kv["x0"] + kv["dx"] * T + kv["gam"] * kv["dh"] * S
        a = np.sqrt(2 * x / (1 - h * x * x) - x * x)
        ax.add_patch(Polygon(np.c_[a, 1e4 * (3 * h - 0.06)], facecolor=LBLUE, edgecolor=BLUE, lw=1.1, label="sheared patch"))
        ax.add_patch(Rectangle((c[0], 1e4 * (c[2] - 0.06)), c[1] - c[0], 1e4 * (c[3] - c[2]), facecolor=LORANGE, alpha=0.65, edgecolor=ORANGE, lw=1.4, label="inscribed rectangle"))
        ax.text((c[0] + c[1]) / 2, 0.5 * 1e4 * ((c[2] - 0.06) + (c[3] - 0.06)), rf"${lab}$", ha="center", va="center", fontsize=14)
        ax.set_title(rf"${lab}$: ${c[4]:.5f}<\beta_{{\rm EM}}<{c[5]:.5f}$", fontsize=10)
        ax.set_xlabel(r"$a/M$")
        if idx % 2 == 0:
            ax.set_ylabel(r"$10^4(\Lambda M^2-3/50)$")
        ax.margins(0.10)
        ax.autoscale_view()
        ax.locator_params(axis="x", nbins=4)
    fig.tight_layout()
    save(fig, os.path.join(F, "rects_2d.png"))

    # 3. mode stability region and contours (centre parameters)
    wmin, wst, Omc, kc = 0.02202044, 0.06220310, 0.01520874, 0.08386386
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.6, 4.1))
    m, R = 2, 129 / 1024
    th = np.linspace(0, np.pi, 181)
    a1.add_patch(Polygon(np.c_[m * wst * np.cos(th), m * wst * np.sin(th)], facecolor=LORANGE, edgecolor=ORANGE, lw=1, label="not covered by earlier theorem"))
    a1.add_patch(Rectangle((-R, 0), 2 * R, R, facecolor="none", edgecolor=BLUE, lw=1.8, label=r"certified contour $\partial\mathcal{R}_2$"))
    a1.plot([m * wmin, m * wst], [0, 0], color=RED, lw=4, solid_capstyle="butt", label="open real interval", zorder=4)
    a1.plot(m * Omc, 0, "o", color=TEAL, ms=7, zorder=5, clip_on=False, label=r"$\delta_c=1$ (factor removed)")
    a1.plot(m * Omc, kc, "s", mfc="white", mec=TEAL, ms=7, zorder=5, label=r"$\delta_c=0$ (no pole)")
    a1.set(xlim=(-0.15, 0.15), ylim=(-0.004, 0.215), xlabel=r"${\rm Re}\,\omega$", ylabel=r"${\rm Im}\,\omega$", title=r"(a) $m=2$")
    a1.legend(loc="upper center", ncol=2, fontsize=8.5, frameon=False)
    cols = ["#9cc3e8", "#6ea3d8", "#4484c2", BLUE, "#123f73"]
    for mm, n in zip((5, 4, 3, 2, 1), (320, 256, 193, 129, 65)):
        r = n / 1024
        a2.add_patch(Rectangle((-r, 0), 2 * r, r, facecolor="none", edgecolor=cols[mm - 1], lw=1.7))
        a2.text(-r + 0.004, r - 0.004, rf"$\mathcal{{R}}_{mm}$", color=cols[mm - 1], va="top", fontsize=11)
    a2.axhline(0, color=GREY, lw=0.8)
    a2.plot([0.229907777, 0.377641260, 0.433208064], [-0.062725076, -0.064662370, -0.064252683], "*", color=RED, ms=12)
    for (x, y, s) in ((0.2299, -0.0627, "(1,1)"), (0.3776, -0.0647, "(1,2)"), (0.4332, -0.0643, "(2,2)")):
        a2.text(x, y - 0.022, s, ha="center", va="top", color=RED, fontsize=9)
    a2.set(xlim=(-0.34, 0.5), ylim=(-0.125, 0.335), xlabel=r"${\rm Re}\,\omega$", ylabel=r"${\rm Im}\,\omega$", title=r"(b) all certified rectangles, and three modes $(m,\ell)$")
    fig.tight_layout()
    save(fig, os.path.join(F, "mode_stability_contour.png"))

    # 4. three spins: beta / (scalar midline fit) would hide the data, so show beta and beta/a^2
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.6, 4.1))
    for rw, fc, ec, lb in ((SCALAR, "none", TEAL, r"scalar, $s=0$, $m=\ell=2$"), (rows, "none", BLUE, r"electromagnetic, $s=-1$, $m=\ell=1$"),
                           (GRAV, "none", ORANGE, r"gravitational, $s=-2$, $m=\ell=2$")):
        boxes(a1, rw, fc, ec, lb)
        am = [r[0] for r in rw] + [rw[-1][1]]
        bm = [r[2] for r in rw] + [rw[-1][3]]
        a2.plot(am, np.array(bm) / np.array(am) ** 2, "o-", color=ec, ms=3.5, lw=1.4, label=lb)
    a1.axhline(0.5, color=RED, lw=1.3, ls="--")
    a1.text(0.03, 0.47, r"$\beta=1/2$", color=RED, va="top")
    a1.set(xlim=(0, 1), ylim=(0, 0.54), xlabel=r"$a/M$", ylabel=r"$\beta$", title="(a) certified enclosures")
    a1.legend(loc="upper left", bbox_to_anchor=(0, 0.86), fontsize=8.5, frameon=False)
    a2.set(xlim=(0, 0.66), ylim=(0.06, 0.096), xlabel=r"$a/M$", ylabel=r"$\beta\,M^2/a^2$", title="(b) box corners divided by $a^2$")
    fig.tight_layout()
    save(fig, os.path.join(F, "three_spins.png"))

    # intro figures
    fig, ax = plt.subplots(figsize=(7.4, 4.0))
    boxes(ax, rows, LBLUE, BLUE)
    ax.axhline(0.5, color=RED, lw=1.5, ls="--")
    ax.text(0.03, 0.485, "above this line the field energy would stay finite", color=RED, va="top", fontsize=10)
    ax.annotate("computer-checked boxes\nthat contain the true value", (0.86, 0.113), (0.42, 0.25), color=BLUE, arrowprops=dict(arrowstyle="->", color=BLUE))
    ax.set(xlim=(0, 1), ylim=(0, 0.54), xlabel="spin of the black hole, $a/M$", ylabel=r"smoothness number $\beta$")
    save(fig, os.path.join(G, "beta_light.png"))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.6, 3.7))
    y = np.linspace(1e-5, 1, 4000)
    a1.plot(y, y ** 0.75, color=TEAL, lw=2.2, label=r"$\beta=0.75$")
    a1.plot(y, y ** 0.02, color=BLUE, lw=2.2, label=r"$\beta=0.02$")
    a1.set(xlabel="distance to the inner horizon", ylabel=r"shape $y^\beta$", ylim=(0, 1.05), title="both reach the edge")
    a1.legend(frameon=False, loc="lower right")
    d = np.logspace(-8, 0, 400)
    for b, c in ((0.75, TEAL), (0.02, BLUE)):
        a2.loglog(d, b * b * (1 - d ** (2 * b - 1)) / (2 * b - 1) + 1e-12, color=c, lw=2.2)
    a2.set(xlabel="how close to the edge we count", ylabel="squared slope added up", ylim=(1e-4, 1e6), title="only one has a finite total")
    a2.invert_xaxis()
    fig.tight_layout()
    save(fig, os.path.join(G, "edge.png"))
    print("6 figures written")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
