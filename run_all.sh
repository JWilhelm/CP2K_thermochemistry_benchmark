#!/bin/bash
# Run all test cases on 2 MPI ranks.
#   run_all.sh geo_opt  <cp2k.psmp of the current CP2K master> <CP2K data folder>
#   run_all.sh <label>  <cp2k.psmp>                            <CP2K data folder>
# The first call optimises all geometries and writes cases/<name>/optimised_geometry.coord,
# every further call runs the vibrational analysis with one binary and writes cases/<name>/vib_<label>.out
# and cases/<name>/vib_<label>.rotational_info
# (labels used here: current_master, pull_request).
#   run_all.sh eps_symmetry <cp2k.psmp> <CP2K data folder>
# runs the vibrational analysis with the other values of EPS_SYMMETRY (cases/<name>/vib_eps_symmetry_<value>.out).
# Case names after the three arguments restrict a call to these cases.
set -u
stage=$1
binary=$2
export CP2K_DATA_DIR=$3
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
shift 3
here=$(cd "$(dirname "$0")" && pwd)

for folder in "$here"/cases/*/; do
  if [ $# -gt 0 ] && [[ " $* " != *" $(basename "$folder") "* ]]; then continue; fi
  cd "$folder" || exit 1
  if [ "$stage" = geo_opt ]; then
    [ -f geo_opt.inp ] || continue
    nice -n 10 mpirun --bind-to none -n 2 "$binary" -i geo_opt.inp -o geo_opt.out
    # last step of the trajectory (xyz file: number of atoms, comment line, atoms)
    natoms=$(head -n 1 geo_opt-pos-1.xyz)
    tail -n "$natoms" geo_opt-pos-1.xyz | sed 's/^/     /' > optimised_geometry.coord
    if [ -f round_decimals ]; then
      mv optimised_geometry.coord optimised_geometry_before_rounding.coord
      awk -v n="$(cat round_decimals)" '{printf "      %-2s %16.*f %16.*f %16.*f\n", $1, n, $2, n, $3, n, $4}' \
        optimised_geometry_before_rounding.coord > optimised_geometry.coord
    fi
  elif [ "$stage" = eps_symmetry ]; then
    for input in vib_eps_symmetry_*.inp; do
      [ -f "$input" ] || continue
      mkdir -p run_eps && cp "$input" optimised_geometry.coord run_eps/ && cd run_eps || exit 1
      nice -n 10 mpirun --bind-to none -n 2 "$binary" -i "$input" -o "../${input%.inp}.out"
      cd .. && rm -rf run_eps
    done
  else
    mkdir -p "run_$stage" && cp vib.inp "run_$stage/" && cd "run_$stage" || exit 1
    [ -f ../optimised_geometry.coord ] && cp ../optimised_geometry.coord .
    nice -n 10 mpirun --bind-to none -n 2 "$binary" -i vib.inp -o "../vib_$stage.out"
    # the moments of inertia and the number of removed rotations are printed into the output of the first replica
    grep 'ROT|' vib-r-0.out > "../vib_$stage.rotational_info"
    cd .. && rm -rf "run_$stage"
  fi
  echo "$(date +%H:%M:%S) $stage $(basename "$folder") done"
done
rm -f "$here"/cases/*/*.wfn* "$here"/cases/*/*.restart* "$here"/cases/*/*.Hessian "$here"/cases/*/*.mol
