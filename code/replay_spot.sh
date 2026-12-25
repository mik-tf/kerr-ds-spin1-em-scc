#!/usr/bin/env bash
# Fast spot-check certificate for paper-check: compiles kds_spin1_cert.c or kds_spin1_scc_2d.c
# at -O0 and -O2 with strict IEEE-754 flags (zero libm, zero FMA/hwsqrt/x87), runs box_m1_l1 or R2s,
# checks -O0 == -O2 via sha256sum, and prints the certified output to stdout.
set -euo pipefail

KIND="${1:?usage: replay_spot.sh <box_m1_l1|R2s> <out_dir>}"
OUT="${2:?usage: replay_spot.sh <box_m1_l1|R2s> <out_dir>}"
DIR="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$OUT"

FLAGS="-std=c99 -fno-fast-math -ffp-contract=off -frounding-math -mno-fma -fno-builtin"

if [ "$KIND" = "box_m1_l1" ]; then
    gcc -O2 $FLAGS "$DIR/kds_spin1_cert.c" -o "$OUT/ms_O2"
    gcc -O0 $FLAGS "$DIR/kds_spin1_cert.c" -o "$OUT/ms_O0"
    "$OUT/ms_O2" cert m=1 l=1 a=0.499999,0.500001 Lam=0.0599998,0.0600002 > "$OUT/O2.txt"
    "$OUT/ms_O0" cert m=1 l=1 a=0.499999,0.500001 Lam=0.0599998,0.0600002 > "$OUT/O0.txt"
elif [ "$KIND" = "R2s" ]; then
    gcc -O2 $FLAGS "$DIR/kds_spin1_scc_2d.c" -o "$OUT/2d_O2"
    gcc -O0 $FLAGS "$DIR/kds_spin1_scc_2d.c" -o "$OUT/2d_O0"
    "$OUT/2d_O2" x0=2.0654296875 dx=0.000244140625 h0=0.0200042724609375 dh=0.00000762939453125 gam=13.7 seed=0.229907776858,-0.062725076271,0.897077798754,0.035485912970 nsub=2 msub=2 mrt=16 mrs=16 rf=2.5 > "$OUT/O2.txt"
    "$OUT/2d_O0" x0=2.0654296875 dx=0.000244140625 h0=0.0200042724609375 dh=0.00000762939453125 gam=13.7 seed=0.229907776858,-0.062725076271,0.897077798754,0.035485912970 nsub=2 msub=2 mrt=16 mrs=16 rf=2.5 > "$OUT/O0.txt"
else
    echo "Unknown kind: $KIND" >&2
    exit 2
fi

h2=$(sha256sum "$OUT/O2.txt" | awk '{print $1}')
h0=$(sha256sum "$OUT/O0.txt" | awk '{print $1}')
test "$h2" = "$h0"
cat "$OUT/O2.txt"
