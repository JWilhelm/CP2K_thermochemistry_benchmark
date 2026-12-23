#!/bin/bash
# Run the short molecular dynamics cases (cases_molecular_dynamics/<name>/md.inp) with one binary on 2 MPI ranks.
#   run_molecular_dynamics.sh <label> <cp2k.psmp> <CP2K data folder>
# writes cases_molecular_dynamics/<name>/md_<label>.out and md_<label>.ener (energies and temperature of every step).
set -u
label=$1
binary=$2
export CP2K_DATA_DIR=$3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
here=$(cd "$(dirname "$0")" && pwd)

for folder in "$here"/cases_molecular_dynamics/*/; do
  cd "$folder" || exit 1
  mkdir "run_$label" && cp md.inp "run_$label/" && cd "run_$label" || exit 1
  nice -n 10 mpirun --bind-to none -n 2 "$binary" -i md.inp -o "../md_$label.out"
  cp md-1.ener "../md_$label.ener"
  cd .. && rm -r "run_$label"
  echo "$(date +%H:%M:%S) $label $(basename "$folder") done"
done
