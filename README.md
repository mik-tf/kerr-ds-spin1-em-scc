# Spin-1 electromagnetic Teukolsky mode stability for sixteen branches and linearized strong cosmic censorship on Kerr-de Sitter black holes

Michaël Perreault (ORCID 0009-0003-0017-7658), Independent researcher

Version 1.0.1, 2026-12-25. (DOI: [10.5281/zenodo.25641774](https://doi.org/10.5281/zenodo.25641774))

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25641774.svg)](https://doi.org/10.5281/zenodo.25641774)

A computer-assisted and analytic proof establishing spin-1 (`s = -1`) electromagnetic Teukolsky mode stability on sixteen harmonic branches near `(a/M, Lambda M^2) = (1/2, 3/50)`, certified `m = 1` quasinormal mode branches with `beta < 1/2` and nonzero Cauchy-horizon connection coefficient along a continuous spin interval and four open 2D rectangles, and generic smooth-data `phi_0` blow-up outside `L^2_loc` at the Cauchy horizon of subextremal Kerr-de Sitter black holes.

## Main results

- **Mode stability (Theorem 1.1 and Proposition 2.1):** For `(m, l)` in `{(1,1), (1,2), (1,3), (2,2), (2,3), (3,3), (4,4), (5,5)}` and their `(-m, l)` reflections, the `s = -1` Teukolsky equation has no nontrivial mode with `Im(omega) >= 0`, `omega != 0` on explicit parameter boxes around `(a/M, Lambda M^2) = (1/2, 3/50)`.
- **One-parameter quasinormal branch (Theorem 1.2):** Along `Lambda M^2 = 3/50`, a continuous branch of `m = 1` modes exists for `a/M in [0.05148640814, 0.9656781735]` with `0.0001692641696 < beta_EM < 0.2056330018 < 1/2` and `|W_CH| > 0.005244350895` across 28 patches and 27 exact hexadecimal joins.
- **Open parameter rectangles (Theorem 1.3 and Lemma 3.1):** Uniform monotonicity certifies `beta_EM < 1/2` and `|W_CH| > 0` across four open 2D rectangles (`R_1`, `R_2`, `R_2s`, `R_3`), including a direct comparison across spins `s in {0, -1, -2}` on `R_2s`.
- **Linearized strong cosmic censorship (Theorem 1.4 and Lemma 4.1):** Using covariant Hertz-potential reconstruction and causal cutoff, generic smooth compactly supported Maxwell data satisfy `phi_0 not in L^2_loc` on a controlled segment of the Cauchy horizon.

## Contents

- `kerr-ds-spin1-em-scc.pdf` and `paper.md`: the research manuscript.
- `intro/`: a plain-language companion introduction (`intro.md`, `intro.pdf`) and figures.
- `figures/`: the manuscript figures and `code/make_figures.py`.
- `code/`: zero-libm C99 directed-rounding interval certifiers (`kds_spin1_cert.c`, `kds_spin1_scc_cert.c`, `kds_spin1_scc_2d.c`), replay scripts (`replay.sh`, `replay_spot.sh`, `jobs.txt`, `c99_cert.json`), and Python verification scripts (`link_check.py`, `verify_mpmath.py`, `verify_maxwell_hertz.py`, `verify_spin1_reconstruction.py`).
- `results/`: archived replay outputs (`results/replay/`), binary audit log (`audit.txt`), `-O0 == -O2` parity check (`o0_o2_compare.txt`), residual-risk audit receipt (`residual_risk_audit_2026-12-25.txt`), and Python verifier outputs.
- `SHA256SUMS.txt`: SHA-256 checksums for code, figures, and archived outputs.
- `PROVENANCE.md`: timeline and authorship record.

## Verification

On x86-64 Linux with `gcc`, `objdump`, and Python 3 (with `mpmath` and `sympy`):

```bash
bash code/replay.sh
python3 code/link_check.py results/replay
python3 code/verify_mpmath.py results/replay
python3 code/verify_maxwell_hertz.py
python3 code/verify_spin1_reconstruction.py
```

`code/replay.sh` compiles the three C99 certifiers at both `-O2` and `-O0` with `-std=c99 -fno-fast-math -ffp-contract=off -frounding-math -mno-fma -fno-builtin`, audits all binaries for zero FMA, zero hardware square root, zero x87, and zero `libm`, and verifies byte-for-byte identity across all 58 paired certified and sabotage jobs.

## Licenses

The manuscripts and figures are under CC BY 4.0 (`LICENSE-paper.md`). The code is under the MIT license (`LICENSE`).
