---
title: 'Spin-1 electromagnetic Teukolsky mode stability for sixteen branches and linearized strong cosmic censorship on Kerr-de Sitter black holes'
description: "Computer-assisted proof of spin-1 electromagnetic Teukolsky mode stability on sixteen branches near (a/M, Lambda M^2) = (1/2, 3/50), certified quasinormal modes with beta < 1/2 along a continuous spin slice and four rectangles, and generic smooth-data Cauchy-horizon blow-up on Kerr-de Sitter black holes."
author: "Michaël Perreault"
date: "2026-12-25"
format: "article"
toc: false
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "Spin-1 mode stability and linearized SCC on Kerr-de Sitter"
header-includes:
  - \numberwithin{theorem}{section}
  - \newtheorem{proposition}[theorem]{Proposition}
  - \usepackage{float}
  - \floatplacement{figure}{H}
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** We prove three results for Maxwell fields (spin $s=-1$) on subextremal Kerr-de Sitter black holes. First, near $(a/M,\Lambda M^2)=(1/2,3/50)$, eight angular branches with $m>0$, and their eight reflections, have no mode with $\mathrm{Im}\,\omega\ge0$ away from the stationary sector $\omega=0$. Second, on the slice $\Lambda M^2=3/50$ a continuous branch of $m=1$ quasinormal modes exists for all $a/M\in[0.05148640814,0.9656781735]$, with $0.0001692<\beta<0.20564$ and nonzero Cauchy-horizon coefficient; four open parameter rectangles are certified as well (with inward-rounded closed subsets recorded in Table 3). Third, wherever $\beta<1/2$ and this coefficient is nonzero, generic smooth compactly supported Maxwell data have $\phi_0\notin L^2_{\mathrm{loc}}$ at a controlled part of the Cauchy horizon. The first two results are computer-assisted.

**Keywords.** Kerr-de Sitter, Maxwell equations, Teukolsky equation, mode stability, strong cosmic censorship, interval arithmetic.

*Version 1.0.1, 2026-12-25. DOI: [10.5281/zenodo.25641774](https://doi.org/10.5281/zenodo.25641774). CC BY 4.0; the accompanying code is MIT-licensed.*

# Introduction {#sec.intro}

Fields outside a black hole with $\Lambda>0$ decay exponentially, while the Cauchy horizon amplifies them. The outcome depends on $\beta=-\mathrm{Im}\,\omega/\kappa_-$. A mode behaves like $y^{1+\beta+i\sigma}$ in the Hertz potential at the Cauchy horizon $y=0$, and the extreme Maxwell scalar like $y^{\beta-1-i\sigma}$. This is square integrable exactly when $\beta>1/2$. Thus $\beta<1/2$ gives blow-up, which *respects* the Christodoulou formulation [Chr] of strong cosmic censorship at the linear level. In contrast to nearly extremal Reissner-Nordström-de Sitter black holes, where numerical studies found $\beta>1/2$ for scalar modes [CCDHJ] and compared smooth against rough data [DRS], rotating Kerr-de Sitter black holes allow $\beta<1/2$ across wide spin ranges [DERS].

Casals and Teixeira da Costa [CT] exclude modes for real $\omega$ outside an interval, and for $\mathrm{Im}\,\omega>0$ outside a half-disk. For $|s|=1$ the interval $\omega/m\in(\omega_{\min},\omega_*)$ and the half-disk $|\omega|<|m|\omega_*$ remain. We close them for the listed branches.

**Main results.** Set $M=1$ and $h=\Lambda/3$.

```{=latex}
\begin{theorem}[mode stability]\label{thm:modes}
```
For $(m,l)=(1,1),(1,2),(1,3),(2,2),(2,3),(3,3),(4,4)$, all $a\in[0.49999999,0.50000001]$ and $\Lambda\in[0.059999998,0.060000002]$, and for $(5,5)$ with $a\in[0.4999999999,0.5000000001]$, $\Lambda\in[0.05999999998,0.06000000002]$, the $s=-1$ Teukolsky equation has no nontrivial mode on the branch with $\mathrm{Im}\,\omega\ge0$, $\omega\ne0$. The same holds for $(-m,l)$. For $(1,1)$ and $(2,2)$ it holds for $a\in[0.499999,0.500001]$, $\Lambda\in[0.0599998,0.0600002]$.
```{=latex}
\end{theorem}
```

<!-- statement
id: thm-modes
label: PROVED
certificate: results/replay/O2_ms_box_m1_l1.txt
-->

```{=latex}
\begin{theorem}[one-parameter branch]\label{thm:scc1d}
```
At $\Lambda=3/50$ there is a continuous family of $m=1$, $s=-1$ quasinormal modes for $a\in[0.05148640814,0.9656781735]$ with $0.0001692641696<\beta(a)<0.2056330018$ and $|W_{CH}(a)|>0.005244350895$.
```{=latex}
\end{theorem}
```

<!-- statement
id: thm-scc1d
label: PROVED
certificate: results/link_check.txt
-->

```{=latex}
\begin{theorem}[open rectangles]\label{thm:scc2d}
```
The bounds of Table 3 hold on each of the four certified open parameter rectangles and on the inward-rounded closed subsets listed in Table 3.
```{=latex}
\end{theorem}
```

<!-- statement
id: thm-scc2d
label: PROVED
certificate: results/replay/O2_2d_R2s.txt
-->

```{=latex}
\begin{theorem}[generic blow-up]\label{thm:generic}
```
For parameters in Theorems \ref{thm:scc1d} and \ref{thm:scc2d} there are smooth compactly supported Maxwell data on $\Sigma_0$ whose solution has $\|\phi_0\|_{L^2(U)}=\infty$ for a small box $U$ at the controlled Cauchy horizon segment. This is unchanged by gauge transformations and by adding stationary electric or magnetic test charge fields on the uncharged Kerr-de Sitter background. In the Fréchet space of smooth divergence-free data on $\Sigma_0$, the data with this blow-up in every box of a countable family chosen off the angular nodal set contain a dense $G_\delta$ set, and their complement is Haar null.
```{=latex}
\end{theorem}
```

<!-- statement
id: thm-generic
label: PROVED
certificate: results/verify_maxwell_hertz.txt
-->

**Related work.** Dafermos and Shlapentokh-Rothman [DSR] proved Cauchy-horizon energy blow-up for rough finite-energy data, whereas Theorem \ref{thm:generic} treats smooth compactly supported data. Scalar and gravitational fields on Kerr-de Sitter were studied numerically in [DERS], which does not cover Maxwell fields. Casals and Teixeira da Costa [CT] proved partial mode stability for all spins, while Hintz [H] proved gravitational mode stability away from extremality and Hintz [H2] (arXiv:2608.25868) proves Klein-Gordon mode stability on all subextremal Kerr-de Sitter spacetimes and states that nonzero integer spin remains open. Padhi (Zenodo 24146364) announces nonlinear stability in the full range using spin $\pm2$; that computer-assisted work is not yet checked by a human expert. Our search, dated 2026-12-25 and recorded in the accompanying archive, found no earlier version of Theorems \ref{thm:modes} to \ref{thm:generic}. OpenAlex, Google Scholar, MathSciNet and zbMATH were not searched.

# Equations {#sec.teukolsky}

Put $\alpha=ha^2$, $\Xi=1+\alpha$, $\Delta=(r^2+a^2)(1-hr^2)-2r$, $K=\Xi(\omega(r^2+a^2)-am)$, and $\kappa_j=|\Delta'(r_j)|/(2\Xi(r_j^2+a^2))$, with horizons $r_-<r_+<r_c$. For $s=-1$ the Teukolsky [Te] radial equation is
$$\Delta R''+\frac{G}{\Delta}R=0,\qquad G=K^2+iK\Delta'+\Delta\left(-4i\omega\Xi r-(1-\alpha)-\lambda+2\Xi^2am\omega-a^2\Xi^2\omega^2\right).$$
With $P=(1-z^2)(1+\alpha z^2)$, $\nu=a\omega$ and $J=\Xi m+sz(\Xi-2\alpha(1-z^2))$, the angular equation is $(PS')'+(Q/P)S=0$, where
$$Q=(\lambda-2\alpha(1+2s^2)z^2)P+(1-z^2)z^2(\Xi^3\nu^2-2\alpha\Xi^2m\nu)-2s\nu\Xi^2z(1-z^2)-J^2.$$
The exponents at a simple root of $\Delta$ are $iK/\Delta'$ and $1-iK/\Delta'$. A mode is ingoing at $r_+$ and outgoing at $r_c$. The map $(\omega,m,\lambda,z)\mapsto(-\bar\omega,-m,\bar\lambda,-z)$ preserves the problem.

```{=latex}
\begin{proposition}[large $l$]\label{prop:large-l}
```
Write the angular operator as $L^{(0)}+R^+_\alpha+W$, where $L^{(0)}$ has eigenvalues $l(l+1)-1$, $l\ge\max(|m|,1)$, $R^+_\alpha\ge0$, and
$$W=\frac{\alpha[(m+sz)^2-4(1+\alpha)sz(m+sz)+4\alpha s^2z^2(1-z^2)]-z^2(\Xi^3\nu^2-2\alpha\Xi^2m\nu)+2s\nu\Xi^2z}{1+\alpha z^2}.$$
Let $M_R,M_I$ be the suprema of $|\mathrm{Re}\,W|,|\mathrm{Im}\,W|$. Then $|\mathrm{Im}\,\lambda|\le M_I$, and if $l+1>M_I$ then $\mathrm{Re}\,\lambda_{m,l}\ge l(l+1)-1-M_R-M_I$.
```{=latex}
\end{proposition}
```

<!-- statement
id: prop-large-l
label: PROVED
-->

```{=latex}
\begin{proof}
```
The decomposition is a rational identity, checked symbolically in `code/verify_spin1_reconstruction.py`. Integration by parts gives $R^+_\alpha\ge0$ and the bound on $\mathrm{Im}\,\lambda$. The min-max principle bounds the self-adjoint part, and adding $i\,\mathrm{Im}\,W$ moves eigenvalues by at most $M_I$, less than half the gap $2(l+1)$ of $L^{(0)}$; the label $l$ is the one obtained by continuation.
```{=latex}
\end{proof}
```

This bounds the angular eigenvalue. It does not by itself exclude radial modes for all large $l$.

# Interval certification {#sec.engines}

The C99 programs use binary64 arithmetic with SSE2 upward rounding and represent $[a,b]$ as $(-a,b)$. Disassembly of all six binaries shows no FMA, hardware square root, x87 or libm use. Decimal box ends above are rounded; the exact binary64 ends are printed in `results/replay`.

## Mode stability {#sec.cert-modes}

$A(\omega,\lambda)$ is the angular Wronskian and $F(\omega,\lambda)$ the radial one, with Frobenius poles removed. The contour is the boundary of $R_m=[-\rho_m,\rho_m]\times[0,\rho_m]$, where $\rho_m$ is a multiple of $1/1024$ above $|m|\omega_*$. On $R_m$ the program encloses one simple zero $\lambda_{m,l}(\omega)$ of $A$, and then computes the winding number of $F(\omega,\lambda_{m,l}(\omega))$. At $r_c$ put $\delta_c=1-\mathrm{Im}\,\omega/\kappa_c+i(\mathrm{Re}\,\omega-m\Omega_c)/\kappa_c$. The factor $1-\delta_c$ is removed, so $\delta_c=1$ can only create an extra zero, never hide one.

Table 1 summarizes the certified winding numbers.

| $(m,l)$ | $\rho_m$ | $W$ | $\lambda$ boxes | Pieces | $A$ evals | $F$ evals |
|:--------|--------------:|---:|----------:|-------:|--------:|--------:|
| (1,1) | 0.0634765625 | 0 | 1 | 64 | 3484 | 64 |
| (1,2) | 0.0634765625 | 0 | 4 | 64 | 2858 | 64 |
| (1,3) | 0.0634765625 | 0 | 16 | 64 | 4511 | 64 |
| (2,2) | 0.1259765625 | 0 | 4 | 82 | 4370 | 100 |
| (2,3) | 0.1259765625 | 0 | 16 | 81 | 6079 | 98 |
| (3,3) | 0.1884765625 | 0 | 16 | 148 | 11274 | 232 |
| (4,4) | 0.25 | 0 | 64 | 306 | 42252 | 548 |
| (5,5) | 0.3125 | 0 | 1024 | 736 | 185539 | 1408 |

: Certified winding numbers for $s=-1$ mode stability across the eight $(m,l)$ branches.

Controls behave as intended: contours around the known modes $(1,1)$ and $(2,2)$ give $W=1$, shifted ones give $W=0$, and contours around a Frobenius pole are rejected.

```{=latex}
\begin{proof}[Proof of Theorem \ref{thm:modes}]
```
Table 1 gives winding zero on $R_m$, so $F$ has no zero there. Outside $R_m$, and for $m=0$, [CT, Theorem 2] applies. The conjugation symmetry gives $-m$.
```{=latex}
\end{proof}
```

![Contours used for mode stability.](figures/mode_stability_contour.png){width=95%}

<!-- audio-description
Two side-by-side frequency-plane plots. Left panel shows the m=2 blue rectangle enclosing the orange region and red real superradiant interval from Casals and Teixeira da Costa, with markers at delta_c = 1 and delta_c = 0. Right panel shows nested certified rectangles R1 through R5 in the upper half-plane (all winding zero) and three damped mode stars (1,1), (1,2), and (2,2) in the lower half-plane.
-->

Figure 1 illustrates how each $\mathcal{R}_m$ encloses both unexcluded regions of [CT] while keeping the known damped modes strictly in the lower half-plane.

## One-parameter branch {#sec.cert-scc1d}

Let $x=r_+$, so $a^2=2x/(1-hx^2)-x^2$. Interval arithmetic gives $d(a^2)/dx\le-0.608303$ on $[1.4375,2.216796875]$, so $x\mapsto a$ is a bijection onto its image. On each patch, 24 Chebyshev nodes and a Newton-Kantorovich contraction enclose $(\omega,\lambda)$. The remainder uses $\Lambda_{24}<3.1$ and $E_0<1.5561\cdot10^{-16}$.

\footnotesize

| Seg. | $x$ | $a$ | Patches | $\beta$ | $\lvert W_{CH}\rvert>$ |
|---:|:---------|:-------------|------:|:----------------|---------------:|
| 0 | 2.21484375 to 2.216796875 | [0.05148640814, 0.0776624879] | 3 | (0.0001692641696, 0.0003859127062) | 9.919925179 |
| 1 | 2.2109375 to 2.21484375 | [0.07766248848, 0.1130413938] | 2 | (0.0003858689005, 0.0008212876618) | 6.314970459 |
| 2 | 2.203125 to 2.2109375 | [0.1130413947, 0.161909572] | 2 | (0.000821064661, 0.001700998429) | 3.947365806 |
| 3 | 2.1875 to 2.203125 | [0.1619095732, 0.2299058689] | 2 | (0.001700096592, 0.003498578729) | 2.35493872 |
| 4 | 2.15625 to 2.1875 | [0.2299058706, 0.3243613458] | 3 | (0.003495659398, 0.007252914301) | 1.294560419 |
| 5 | 2.125 to 2.15625 | [0.3243613482, 0.3953593835] | 2 | (0.007243736511, 0.01123535445) | 0.8561529522 |
| 6 | 2.09375 to 2.125 | [0.3953593864, 0.4540222695] | 2 | (0.01122028807, 0.01545926297) | 0.6128965826 |
| 7 | 2.0625 to 2.09375 | [0.4540222729, 0.5046537659] | 1 | (0.01543269432, 0.0199593752) | 0.4547433964 |
| 8 | 2.03125 to 2.0625 | [0.5046537697, 0.549463929] | 1 | (0.01990729157, 0.0247200185) | 0.3493922638 |
| 9 | 2.0 to 2.03125 | [0.5494639331, 0.5897678224] | 1 | (0.02465630145, 0.02977362108) | 0.2734522566 |
| 10 | 1.96875 to 2.0 | [0.5897678268, 0.6264235692] | 1 | (0.02969773361, 0.03513973212) | 0.2168158211 |
| 11 | 1.9375 to 1.96875 | [0.6264235739, 0.6600278649] | 1 | (0.03505106562, 0.0408395732) | 0.1735187887 |
| 12 | 1.90625 to 1.9375 | [0.6600278698, 0.6910153701] | 1 | (0.04073743496, 0.04689624192) | 0.139800906 |
| 13 | 1.875 to 1.90625 | [0.6910153752, 0.7197141388] | 1 | (0.04677983981, 0.05333493451) | 0.1131688309 |
| 14 | 1.84375 to 1.875 | [0.7197141441, 0.7463787575] | 1 | (0.0532033582, 0.06018319385) | 0.0919021845 |
| 15 | 1.8125 to 1.84375 | [0.7463787631, 0.7712112655] | 1 | (0.06003539177, 0.06747118909) | 0.07477530769 |
| 16 | 1.78125 to 1.8125 | [0.7712112713, 0.7943749515] | 1 | (0.06730593984, 0.07523203266) | 0.06089166798 |
| 17 | 1.75 to 1.78125 | [0.7943749574, 0.816003786] | 2 | (0.07508120559, 0.08343673464) | 0.0500880295 |
| 18 | 1.71875 to 1.75 | [0.8160037921, 0.8362090672] | 1 | (0.08329746747, 0.09232164889) | 0.04033236143 |
| 19 | 1.6875 to 1.71875 | [0.8362090734, 0.8550842229] | 1 | (0.09209444115, 0.1017348792) | 0.03275086352 |
| 20 | 1.65625 to 1.6875 | [0.8550842293, 0.8727083586] | 1 | (0.1014827748, 0.1117908897) | 0.02652638003 |
| 21 | 1.625 to 1.65625 | [0.8727083651, 0.8891489277] | 1 | (0.1115110552, 0.1225440928) | 0.02141284795 |
| 22 | 1.59375 to 1.625 | [0.8891489343, 0.9044637745] | 1 | (0.1222331004, 0.1340549829) | 0.01721294042 |
| 23 | 1.5625 to 1.59375 | [0.9044637812, 0.9187027203] | 1 | (0.1337086475, 0.1463909579) | 0.01376703866 |
| 24 | 1.53125 to 1.5625 | [0.9187027271, 0.9319088094] | 1 | (0.1460041224, 0.1596272786) | 0.01094502748 |
| 25 | 1.5 to 1.53125 | [0.9319088163, 0.9441192986] | 1 | (0.1591935176, 0.1738481652) | 0.008640137968 |
| 26 | 1.46875 to 1.5 | [0.9441193056, 0.9553664504] | 1 | (0.1733593745, 0.189148051) | 0.006764264462 |
| 27 | 1.4375 to 1.46875 | [0.9553664575, 0.9656781735] | 1 | (0.1885938684, 0.2056330018) | 0.005244350895 |

: The 28 certified segments (38 linked patches) along $\Lambda M^2 = 3/50$.

\normalsize

```{=latex}
\begin{proof}[Proof of Theorem \ref{thm:scc1d}]
```
At all 27 joins the end enclosure of one segment lies in the uniqueness ball of the next, with worst forward ratio $0.8996<1$ (`code/link_check.py`), and adjacent $\beta$ intervals overlap. Six sabotaged inputs (wrong $m$, wrong seed, false $\beta$ bound, inflated ball, subextremality violated) are rejected at both `-O0` and `-O2`.
```{=latex}
\end{proof}
```

![Certified bounds along the branch.](figures/beta_w_scc.png){width=95%}

<!-- audio-description
Two side-by-side panels for the 28 certified segments across spin a/M from 0.0515 to 0.9657. Left panel shows blue enclosures of beta_EM rising smoothly to 0.2056 below the red dashed threshold at 0.5, with an inset zoom on small spin. Right panel shows logarithmic lower bounds on |W_CH| alternating blue and orange across segments, staying above 0.00524.
-->

Figure 2 confirms that $\beta_{\mathrm{EM}}(a)$ remains uniformly below $1/2$ and $|W_{CH}(a)|$ remains bounded away from zero throughout the slice.

## Open rectangles {#sec.cert-scc2d}

```{=latex}
\begin{lemma}[2D Hermite remainder]\label{lem:cheb2d}
```
Let $g$ be continuous on $[-1,1]^2$, analytic in $t$ near $|t|\le T$ for each real $s$, and in $s$ near $|s|\le T$ for each real $t$. Then
$$\sup|g|\le\Lambda_{24}^2\max_{j,k}|g(t_j,t_k)|+\Lambda_{24}E_0\sup_{|t|\le T,\,s\in[-1,1]}|g|+E_0\sup_{t\in[-1,1],\,|s|\le T}|g|.$$
```{=latex}
\end{lemma}
```

<!-- statement
id: lem-cheb2d
label: PROVED
-->

```{=latex}
\begin{proof}
```
Write $g-I_tI_sg=(g-I_sg)+I_s(g-I_tg)$, apply the one-variable bound to each term, and use $\|I_tI_s\|\le\Lambda_{24}^2$.
```{=latex}
\end{proof}
```

Table 3 lists the four certified open rectangles and their inward-rounded closed subsets.

| Box | $a$ | $\Lambda$ | $\beta$ | $\lvert W_{CH}\rvert>$ |
|:--|:--|:--|:--|--:|
| $R_1$ | [0.2444457008, 0.2693745076] | [0.05982971214, 0.06019592263] | (0.003936906689, 0.00491524792) | 1.808197185 |
| $R_2$ | [0.4884802429, 0.5117673074] | [0.05928039573, 0.06074523903] | (0.01815505764, 0.02091074239) | 0.4372142726 |
| $R_{2s}$ | [0.4999051398, 0.5006345191] | [0.05998992942, 0.06003570534] | (0.01946543395, 0.0195515277) | 0.470413049 |
| $R_3$ | [0.8871779952, 0.8911033602] | [0.05981689475, 0.06018310524] | (0.1207431619, 0.1240527239) | 0.02112967231 |

: Certified rectangles ($R_1, R_2, R_{2s}, R_3$). Printed endpoints are inward roundings (`up` on lower ends, `dn` on upper ends) of the certified minimax bounds over $(t,s)\in[-1,1]^2$, so each closed rectangle sits strictly inside the open interior of the certified image.

```{=latex}
\begin{proof}[Proof of Theorem \ref{thm:scc2d}]
```
For each of the four patches $R_1, R_2, R_{2s}, R_3$ in Table 3, the 2D certifier applies Lemma \ref{lem:cheb2d} to enclose $(\omega,\lambda)$ on $(t,s)\in[-1,1]^2$ and certifies $\beta_{\mathrm{EM}}$ and $|W_{CH}|>0$ over the closed square $[-1,1]^2$. On each patch, $x\ge 1.62$ and $h(s)x^2 < 0.096 < 0.1$, so
$$\frac{\partial(a^2)}{\partial x}(x, h) = \frac{2(1+hx^2)}{(1-hx^2)^2} - 2x < \frac{2.2}{0.81} - 3.24 < -0.52 < 0.$$
Since $\partial x/\partial t = dx > 0$, for every fixed $s\in[-1,1]$ the map $t \mapsto a(x(t,s),h(s))$ is continuous and strictly decreasing on $[-1,1]$. Its image therefore covers $[a(x(+1,s),h(s)),\, a(x(-1,s),h(s))] \supset [a_{\mathrm{left}}, a_{\mathrm{right}}]$, where $a_{\mathrm{left}} = \sup_s a(x(+1,s),h(s))$ and $a_{\mathrm{right}} = \inf_s a(x(-1,s),h(s))$. Because the printed endpoints in Table 3 are inward-rounded from these extrema, each closed product rectangle in Table 3 lies strictly inside the open interior of the certified image, and the certified bounds hold on both the closed rectangle and its open interior.
```{=latex}
\end{proof}
```

![Sheared patches and all four inscribed rectangles.](figures/rects_2d.png){width=95%}

<!-- audio-description
Four panels arranged two by two showing the four certified 2D parameter patches R_1, R_2, R_2s, and R_3 in spin a/M versus scaled cosmological constant 10^4(Lambda M^2 - 3/50). Each panel displays the sheared light-blue parameter patch containing its inscribed translucent orange Cartesian rectangle, including the tight rectangle R_2s near a = 0.50 used for the spin comparison.
-->

Figure 3 shows each inscribed Cartesian rectangle sitting strictly inside its sheared parameter patch.

## Independent check and comparison of spins {#sec.compare}

A separate mpmath program (36 digits) found 0 violations: it checks frequencies and $\beta$ at 56 segment ends and at samples in each rectangle, windings for $m=1,2,3$, and the Regge-Wheeler limit at $a=0$. It confirms $W_{CH}\ne0$, but its normalisation differs, so the floors themselves are not compared.

On the third rectangle $R_{2s}$ the companion spin-2 paper [Per26b] certifies $0.01923637513<\beta<0.01932144533$ for its $m=2$ branch. The electromagnetic interval lies strictly above it. The scalar $m=2$ branch of [Per26a] has $\beta$ near $0.0206$ at $a=1/2$. So, for these branches, gravity gives the strongest blow-up, then electromagnetism, then the scalar field. We do not prove that these are the slowest modes of each spin.

![Comparison of the three spins.](figures/three_spins.png){width=95%}

<!-- audio-description
Two side-by-side plots comparing scalar (s=0, m=l=2), electromagnetic (s=-1, m=l=1), and gravitational (s=-2, m=l=2) modes. Left panel overlays the certified beta enclosures up to a/M = 0.966 below beta = 0.5. Right panel plots beta M^2 / a^2 up to a/M = 0.65, showing the gravitational curve lowest, electromagnetic in the middle, and scalar highest.
-->

Figure 4 displays the comparison across the three spins along $\Lambda M^2 = 3/50$.

# Smooth data and blow-up {#sec.blowup}

We prove Theorem \ref{thm:generic}. Fix parameters covered by Theorem \ref{thm:scc1d} or \ref{thm:scc2d}, and let $\psi$ be the certified mode, with $0<\beta<1/2$ and $W_{CH}\ne0$.

```{=latex}
\begin{lemma}[regular charts and causal domain]\label{lem:charts}
```
Define outgoing coordinates $(u, r, \theta, \phi_{\mathrm{o}})$ by $du = dt - \frac{\Xi(r^2+a^2)}{\Delta}\,dr$, $d\phi_{\mathrm{o}} = d\phi - \frac{\Xi a}{\Delta}\,dr$, and ingoing coordinates $(v, r, \theta, \phi_{\mathrm{in}})$ by $dv = dt + \frac{\Xi(r^2+a^2)}{\Delta}\,dr$, $d\phi_{\mathrm{in}} = d\phi + \frac{\Xi a}{\Delta}\,dr$. Then:

1. In outgoing coordinates, the metric $g_{\mathrm{out}}$ and the Kinnersley tetrad $(l, n, m, \bar m)$ (with $l = \partial_r$) are real-analytic across $\mathcal{H}_c^+$ and $\mathcal{CH}_R^+$. In ingoing coordinates, $g_{\mathrm{in}}$ and the boosted tetrad $(\Delta l, \Delta^{-1}n, m, \bar m)$ are real-analytic across $\mathcal{H}_R^+$.
2. Wherever the corresponding coordinates are regular, the functions $\tau_{\mathrm{in}} = v - \Xi r$ and $\tau_* = -(u + \Xi r)$ have timelike gradients ($\rho^2|\nabla \tau|^2 \le -\Xi^2 r^2 < 0$). With the exterior oriented by $t$, $\tau_{\mathrm{in}}$ increases to the future across $\mathcal{H}_R^+$ into the interior $\{r_- < r < r_+\}$, where $r$ decreases to the future and $\tau_*$ increases to the future smoothly across $\mathcal{CH}_R^+$.
3. Consequently, one can choose a smooth spacelike Cauchy surface $\Sigma_0$ crossing both $\mathcal{H}_R^+$ and $\mathcal{H}_c^+$ (given by level sets of $v - \Xi r$ near $r_+$ and $u + \Xi r$ near $r_c$) such that for any sufficiently small open box $U_{\mathrm{int}} \subset \{r_- < r < r_+\}$ abutting $\mathcal{CH}_R^+$, every past-directed causal curve from $U_{\mathrm{int}}$ exits the interior through $\mathcal{H}_R^+$ and meets $\Sigma_0$ in a compact subset $\Sigma_1 \subset \mathrm{int}\,\Sigma_0$.
```{=latex}
\end{lemma}
```

<!-- statement
id: lem-charts
label: PROVED
certificate: results/verify_spin1_reconstruction.txt
-->

```{=latex}
\begin{proof}
```
Parts 1 and 2 follow by direct substitution into the Kerr-de Sitter metric and Kinnersley tetrad, checked symbolically in `code/verify_spin1_reconstruction.py` and `code/verify_maxwell_hertz.py`. In the interior ($\Delta < 0$), $g^{-1}(d\tau_{\mathrm{in}}, dr) = \Xi(r^2+a^2-\Delta)/\rho^2 > 0$ and $g^{-1}(d\tau_{\mathrm{in}}, d(u+\Xi r)) > 0$, placing $d\tau_{\mathrm{in}}$ and $d(u+\Xi r)$ in opposite light cones, so $r$ decreases and $\tau_*$ increases to the future. For Part 3, gluing the level sets $v - \Xi r = \mathrm{const}$ near $r_+$ and $u + \Xi r = \mathrm{const}$ near $r_c$ yields a smooth spacelike slice $\Sigma_0$ crossing both horizons. Any past causal curve from a small box $U_{\mathrm{int}}$ near a point of $\mathcal{CH}_R^+$ with $u$ bounded below cannot hit the left Cauchy horizon and must cross $\mathcal{H}_R^+$ in the past of the gluing region, hence meets $\Sigma_0$ in a compact subset $\Sigma_1 \subset \mathrm{int}\,\Sigma_0$.
```{=latex}
\end{proof}
```

```{=latex}
\begin{proof}[Proof of Theorem \ref{thm:generic}]
```
We combine the Hertz-potential calculation with the causal cutoff of Lemma \ref{lem:charts} and a Baire/Haar genericity step.

**Step 1: a Maxwell field from the mode and regular-chart exponent.** Near the Cauchy horizon $r = r_-$, put $y = r - r_- > 0$. Since $\Delta > 0$ on $(0, r_-)$ and $\Delta < 0$ on $(r_-, r_+)$, we have $\Delta'(r_-) < 0$, so $\kappa_- = -\Delta'(r_-)/(2\Xi(r_-^2+a^2))$. The Boyer-Lindquist radial equation has indicial roots $\rho_{\mathrm{sm}} = iK(r_-)/\Delta'(r_-)$ and $\rho_{\mathrm{ns}} = 1 - iK(r_-)/\Delta'(r_-)$. Substituting $\omega = \mathrm{Re}\,\omega - i\beta\kappa_-$ and $\Omega_- = a/(r_-^2+a^2)$ gives
$$\rho_{\mathrm{sm}} = \frac{i\Xi(\omega(r_-^2+a^2)-am)}{-2\Xi(r_-^2+a^2)\kappa_-} = -\frac{\beta}{2} - i\,\frac{\sigma}{2}, \qquad \sigma := \frac{\mathrm{Re}\,\omega - m\Omega_-}{\kappa_-} \in \mathbb{R}.$$
Passing from Boyer-Lindquist coordinates $(t, r, \theta, \phi)$ to the regular outgoing chart $(u, r, \theta, \phi_{\mathrm{o}})$ multiplies $R(r)$ by $e^{-i\omega r^* + i m r^\#}$, whose logarithmic derivative is $-iK(r)/\Delta(r) \sim -\rho_{\mathrm{sm}}/y$. Thus $e^{-i\omega r^* + i m r^\#} = c_* y^{-\rho_{\mathrm{sm}}}(1 + O(y))$ ($c_* \ne 0$), which turns the Frobenius exponent $\rho_{\mathrm{sm}}$ into $0$ and the second Frobenius exponent $\rho_{\mathrm{ns}}$ into $\rho_{\mathrm{ns}} - \rho_{\mathrm{sm}} = 1 - 2\rho_{\mathrm{sm}} = 1 + \beta + i\sigma$. Because $W_{CH}\ne0$, in the outgoing chart the Hertz potential $\psi$ takes the form
$$\psi(u, y, \theta, \phi_{\mathrm{o}}) = e^{-i\omega u + i m \phi_{\mathrm{o}}} S(\theta)\bigl[B\,y^{1+\beta+i\sigma}(1 + O(y)) + A_{\mathrm{sm}}(1 + O(y))\bigr], \qquad B \ne 0.$$

Set $A_b = -l_b(\delta + 2\beta_{NP} + \tau)\psi + m_b(D + \rho)\psi$, where $\beta_{NP}$ is the spin coefficient. A direct computation in the outgoing chart $(u, r, \theta, \phi_{\mathrm{o}})$, checked symbolically in `code/verify_maxwell_hertz.py`, gives $\nabla^a F_{ab} = 0$ when $T\psi = 0$, together with $F(l, m) = 0$ and $F(l, \bar m) = \partial_r^2 \psi$. The real Maxwell field $\mathrm{Re}\,F = \frac{1}{2}(F + \bar F)$ therefore has $\phi_0 = (\mathrm{Re}\,F)(l, m) = \frac{1}{2}\partial_r^2 \bar\psi$. Conjugating $\psi$ reverses the imaginary exponent to $y^{1+\beta-i\sigma}$, and differentiating twice with respect to $y$ yields
$$\phi_0 \sim c\,(1+\beta-i\sigma)(\beta-i\sigma)\,e^{i\bar\omega u - i m \phi_{\mathrm{o}}}\overline{S(\theta)}\,y^{\beta-1-i\sigma}(1 + O(y)) + O(1), \qquad c = \frac{\overline{B}}{2} \ne 0.$$
Here the prefactor has modulus at least $\beta(1+\beta) > 0$. Since $S(\theta)$ is a nontrivial analytic solution of $(PS')' + (Q/P)S = 0$ on $(-1, 1)$, its zeros are isolated. Choosing $U_{\mathrm{int}}$ away from the nodal set of $S$ ensures $|S(\theta)| \ge c_0 > 0$ on $U_{\mathrm{int}}$, so $|\phi_0|^2 \sim |c|^2 \beta^2(1+\beta)^2 |S(\theta)|^2 y^{2\beta-2}$ is not integrable on $U_{\mathrm{int}}$ at $y = 0$ because $\beta < 1/2$.

**Step 2: compactly supported data.** By Lemma \ref{lem:charts}(1), the mode $\psi$ is smooth across $\mathcal{H}_R^+$ and $\mathcal{H}_c^+$, though not compactly supported on $\Sigma_0$. Taking $\Sigma_0$, $U_{\mathrm{int}}$, and $\Sigma_1 \subset \mathrm{int}\,\Sigma_0$ as in Lemma \ref{lem:charts}(3), choose $c_1 \in C_c^\infty(\mathrm{int}\,\Sigma_0)$ with $c_1 = 1$ near $\Sigma_1$. Cut off the Cauchy data of the potential $\psi$ on $\Sigma_0$ by $c_1$ and solve the Teukolsky equation, which in smooth charts is a linear wave equation with smooth coefficients [BGP]. By domain of dependence (Lemma \ref{lem:charts}(3) and [BGP]), the new potential $\tilde\psi$ equals $\psi$ on $U_{\mathrm{int}}$. By Wald's adjoint identity [Wa] (checked symbolically as identity H2 in `code/verify_maxwell_hertz.py`), the Hertz map sends $\tilde\psi$ to an exact solution $f_0$ of Maxwell's equations whose initial data on $\Sigma_0$ are smooth, compactly supported, and satisfy the divergence-free constraints. By Step 1, $\phi_0[f_0] \notin L^2(U_{\mathrm{int}})$.

**Step 3: gauge and test charges.** Since $\phi_0$ depends only on the field strength $F$, a gauge transformation leaves $\phi_0$ unchanged. As checked in `code/verify_maxwell_hertz.py` (check H4b), the stationary electric and magnetic test charge fields on the uncharged Kerr-de Sitter background solve Maxwell's equations with $\phi_0 = \phi_2 = 0$ and smooth $\phi_1$, so adding them does not change $\phi_0$ (the coupled Kerr-Newman-de Sitter metric and nonlinear Einstein-Maxwell equations are not treated here).

**Step 4: genericity.** Let $X$ be the Fréchet space of smooth constraint-satisfying Maxwell data supported in a fixed compact subset of $\mathrm{int}\,\Sigma_0$ containing $\mathrm{supp}(f_0)$, and put
$$V = \{f \in X : \|\phi_0[f]\|_{L^2(U_{\mathrm{int}})} < \infty\}.$$
Then $V$ is a linear subspace and $f_0 \notin V$. By continuous dependence on compact subsets of the interior and Fatou's lemma, each set $\{\|\phi_0[f]\|_{L^2(U_{\mathrm{int}})} \le n\}$ is closed, so $V$ is an $F_\sigma$. A proper subspace of a Fréchet space has empty interior, so $V$ is meager. For any $f \in X$, the line $f + s f_0$ meets $V$ in at most one $s$, so Lebesgue measure on $\{s f_0 : 0 \le s \le 1\}$ witnesses that $V$ is Haar null. Choosing a countable family of small boxes $U_i$ along the controlled Cauchy-horizon segment off the nodal set of $S(\theta)$ (so $|S(\theta)| \ge c_i > 0$ on each $U_i$), a countable union of meager Haar-null sets remains meager and Haar null.
```{=latex}
\end{proof}
```

# Concluding remarks {#sec.scope}

Since $\beta<1/2$, generic linear electromagnetic fields fail to be locally square integrable at the Cauchy horizon. This **supports** the Christodoulou form of strong cosmic censorship in these ranges, at the linear level. Several questions stay open.

- Mode stability is proved only for the listed $(m,l)$ and boxes; we give no bound uniform in $l$.
- The certified modes are not proved to be the slowest ones.
- Nothing is claimed near extremality, or outside the stated parameter ranges.
- The nonlinear Einstein-Maxwell problem (and the coupled Kerr-Newman-de Sitter background) is not treated.
- The proof is computer assisted and has not been refereed or formalised.

Together, the winding exclusions, continuous branch and rectangle certificates, and Hertz-potential reconstruction isolate the linear electromagnetic instability mechanism within these explicit parameter limits.

# Code and data {#sec.code}

The code and data are archived at https://github.com/mik-tf/kerr-ds-spin1-em-scc (DOI: 10.5281/zenodo.25641774). Programs are in `code/` (`kds_spin1_cert.c`, `kds_spin1_scc_cert.c`, `kds_spin1_scc_2d.c`, `link_check.py`, `verify_mpmath.py`, `verify_spin1_reconstruction.py`, `verify_maxwell_hertz.py`, `replay.sh`, `replay_spot.sh`, and `make_figures.py`), and archived outputs are in `results/`. All three C99 certifiers are compiled with GCC 13.3.0 using strict IEEE-754 flags (`-std=c99`, `-fno-fast-math`, `-ffp-contract=off`, `-frounding-math`, `-mno-fma`, `-fno-builtin`) with zero `libm`, FMA, hardware square-root, or x87 instructions, and all 58 paired runs in `results/replay/` produce byte-identical outputs and exit codes at `-O0` and `-O2` (`results/o0_o2_compare.txt`).

# Use of AI {#sec.ai .unnumbered}

Claude (Anthropic), Gemini (Google) and Grok (xAI) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, figures, checks, literature search and drafting.

# References {#sec.references .unnumbered}

[BGP] C. Baer, N. Ginoux, F. Pfaeffle, *Wave equations on Lorentzian manifolds and quantization*, European Mathematical Society (2007), [arXiv:0806.1036](https://arxiv.org/abs/0806.1036).

[CCDHJ] V. Cardoso, J. L. Costa, K. Destounis, P. Hintz, A. Jansen, *Quasinormal modes and strong cosmic censorship*, Phys. Rev. Lett. 120 (2018), 031103, [arXiv:1711.10502](https://arxiv.org/abs/1711.10502).

[Chr] D. Christodoulou, *The formation of black holes in general relativity*, European Mathematical Society (2009), [arXiv:0805.3880](https://arxiv.org/abs/0805.3880).

[CT] M. Casals, R. Teixeira da Costa, *Hidden spectral symmetries and mode stability of subextremal Kerr(-de Sitter) black holes*, Commun. Math. Phys. 394 (2022), 797-832, [arXiv:2105.13329](https://arxiv.org/abs/2105.13329).

[DERS] O. J. C. Dias, F. C. Eperon, H. S. Reall, J. E. Santos, *Strong cosmic censorship in de Sitter space*, Phys. Rev. D 97 (2018), 104060, [arXiv:1801.09694](https://arxiv.org/abs/1801.09694).

[DRS] O. J. C. Dias, H. S. Reall, J. E. Santos, *Strong cosmic censorship: taking the rough with the smooth*, J. High Energy Phys. 2018, no. 10, 001, [arXiv:1808.02895](https://arxiv.org/abs/1808.02895).

[DSR] M. Dafermos, Y. Shlapentokh-Rothman, *Rough initial data and the strength of the blue-shift instability on cosmological black holes with $\Lambda > 0$*, Class. Quantum Grav. 35 (2018), 195010, [arXiv:1805.08764](https://arxiv.org/abs/1805.08764).

[H] P. Hintz, *Mode stability and shallow quasinormal modes of Kerr-de Sitter black holes away from extremality*, J. Eur. Math. Soc. 27 (2025), 4891-4996, [arXiv:2112.14431](https://arxiv.org/abs/2112.14431).

[H2] P. Hintz, *Mode stability for the Klein-Gordon equation on subextremal Kerr-de Sitter spacetimes*, preprint (2026), [arXiv:2608.25868](https://arxiv.org/abs/2608.25868).

[Te] S. A. Teukolsky, *Perturbations of a rotating black hole. I. Fundamental equations for gravitational, electromagnetic, and neutrino-field perturbations*, Astrophys. J. 185 (1973), 635-647, doi:10.1086/152444.

[Wa] R. M. Wald, *Construction of solutions of gravitational, electromagnetic, or other perturbation equations from solutions of decoupled equations*, Phys. Rev. Lett. 41 (1978), 203-206, doi:10.1103/PhysRevLett.41.203.

[Per26a] M. Perreault, companion paper on scalar (spin-0) mode stability and strong cosmic censorship in Kerr-de Sitter, 2026, in the same public repository.

[Per26b] M. Perreault, companion paper on the spin-2 Teukolsky equation in Kerr-de Sitter, 2026, doi:10.5281/zenodo.25620868.
