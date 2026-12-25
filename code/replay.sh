#!/usr/bin/env bash
# Replays every certificate of the paper: each line of jobs.txt is run from an -O2 and an -O0 build
# with strict IEEE-754 flags, and the two outputs must be byte-identical.
# Usage: replay.sh OUTDIR [JOBS=4] [PROG=all|ms|1d|2d]
set -euo pipefail
OUT="${1:?output directory}"; JOBS="${2:-4}"; ONLY="${3:-all}"
DIR="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$OUT"
FLAGS="-std=c99 -fno-fast-math -ffp-contract=off -frounding-math -mno-fma -fno-builtin"
for o in 2 0; do
  gcc -O$o $FLAGS "$DIR/kds_spin1_cert.c" -o "$OUT/ms_O$o"
  gcc -O$o $FLAGS "$DIR/kds_spin1_scc_cert.c" -o "$OUT/1d_O$o"
  gcc -O$o $FLAGS "$DIR/kds_spin1_scc_2d.c" -o "$OUT/2d_O$o"
done
: > "$OUT/audit.txt"
for b in ms_O2 ms_O0 1d_O2 1d_O0 2d_O2 2d_O0; do
  objdump -d "$OUT/$b" > "$OUT/$b.dis"
  bad=$(awk '{for(i=2;i<=NF;i++)print $i}' "$OUT/$b.dis" | grep -cE '^(v?fn?m(add|sub)[0-9]*[sp][sd]|v?r?sqrt[sp][sd]|fld[a-z0-9]*|fst[a-z]*|fadd|faddp|fmul|fmulp|fdiv|fdivp|fcom|fsqrt)$' || true)
  libm=$(ldd "$OUT/$b" | grep -c libm || true)
  echo "$b: fma/hwsqrt/x87=$bad libm=$libm ldmxcsr=$(grep -c ldmxcsr "$OUT/$b.dis")" | tee -a "$OUT/audit.txt"
  rm "${OUT:?}/$b.dis"
  test "$bad" -eq 0 && test "$libm" -eq 0
done
run_one() { # prog name opt args...
  local p="$1" n="$2" o="$3"; shift 3
  local rc=0; "$OUT/${p}_O$o" "$@" > "$OUT/O${o}_${p}_$n.txt" || rc=$?
  echo "$rc" > "$OUT/O${o}_${p}_$n.rc"
}
export OUT; export -f run_one
grep -v '^#' "$DIR/jobs.txt" | awk -v only="$ONLY" 'only=="all"||$1==only{r=$0;sub(/^[^ ]+ [^ ]+ /,"",r);for(o=2;o>=0;o-=2)print $1,$2,o,r}' \
  | xargs -P "$JOBS" -L 1 bash -c 'run_one "$@"' _
fail=0; n=0
while read -r p name _; do
  [ "$ONLY" = all ] || [ "$ONLY" = "$p" ] || continue
  a="$OUT/O2_${p}_$name"; b="$OUT/O0_${p}_$name"; n=$((n+1))
  if ! cmp "$a.txt" "$b.txt" || ! cmp "$a.rc" "$b.rc"; then echo "DIFF $p $name"; fail=1; fi
  rc=$(cat "$a.rc")
  if [ "$p" != ms ]; then
    case "$name" in sab*) [ "$rc" -ne 0 ] || { echo "SABOTAGE ACCEPTED $p $name"; fail=1; } ;;
      *) [ "$rc" -eq 0 ] || { echo "NOT CERTIFIED $p $name"; fail=1; } ;; esac
  else case "$name" in box*) [ "$rc" -eq 0 ] || { echo "NOT CERTIFIED $p $name"; fail=1; } ;; esac; fi
done < <(grep -v '^#' "$DIR/jobs.txt")
echo "$n job pairs compared, fail=$fail"
if [ "$ONLY" = all ] || [ "$ONLY" = 1d ]; then
  python3 "$DIR/link_check.py" "$OUT"/O2_1d_s[0-9][0-9].txt | tee "$OUT/link_check.txt"
fi
(cd "$OUT" && sha256sum O[02]_*.txt > SHA256SUMS.txt)
exit $fail
