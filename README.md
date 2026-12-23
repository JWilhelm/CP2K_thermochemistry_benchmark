# CP2K: thermochemistry after a vibrational analysis (issue cp2k/cp2k#5914)

`RUN_TYPE VIBRATIONAL_ANALYSIS` with `THERMOCHEMISTRY` prints the entropy, the enthalpy correction H-U, the Gibbs
energy correction and the heat capacity of a molecule in the gas phase (rigid rotor, harmonic oscillator, ideal gas).
This repository compares the printed values with the textbook formulas for 50 test cases, with the current CP2K
master and with the pull request.

## What is wrong in the current CP2K master

1. **Every non-linear molecule is treated as a linear one.** The routine decides with
   `IF (inertia_kg(1)*inertia_kg(2)*inertia_kg(3) > 1.0_dp)` whether a molecule is non-linear. `inertia_kg` are the
   three principal moments of inertia in kg m^2, about 1e-47 to 1e-44 for a molecule, so their product is about
   1e-141 to 1e-134 (column "product" in `table_all_cases.md`) and never larger than 1. A non-linear molecule
   therefore gets the rotational partition function of a linear molecule built from its largest moment of inertia
   only, the entropy R (ln q + 1) instead of R (ln q + 3/2), the energy RT instead of 3/2 RT and the heat capacity
   R instead of 3/2 R.
2. **The spin multiplicity is ignored**: the electronic entropy R ln(2S+1) is computed with 2S+1 = 1 for every system.
3. **An imaginary frequency gives NaN** for the entropy and the Gibbs energy correction and enters the zero-point
   energy and the enthalpy correction as a negative frequency (transition states).
4. **With `FULLY_PERIODIC`** (rotations are not removed from the Hessian matrix) the moments of inertia are never
   set, and the entropy is printed as -Infinity.
5. **A linear molecule with slightly inaccurate coordinates loses a bending vibration.** The vibrational analysis
   removes a rotation around a principal axis from the Hessian matrix as soon as the moment of inertia around it
   exceeds 5.0E-10 atomic units (electron mass x bohr^2). HCN with coordinates rounded to six decimals has 5.7E-9
   around its molecular axis, so three rotations instead of two are removed and only 3N-6 instead of 3N-5 vibrations
   are left. The thermochemistry of the current CP2K master then misses one bending vibration (entropy -0.7 to
   -18 J/(mol K), Gibbs energy correction up to -4.6 kJ/mol too low for HCN, C2H2, CO2). With the corrected
   rotational formula alone it would get much worse (three rotations with one moment of inertia of nearly zero:
   entropy -31 to -97 J/(mol K), Gibbs energy correction +5 to +24 kJ/mol; column "pull request without the test for
   nearly linear molecules", an earlier state of the pull request, run for nine cases).

The rotational symmetry number, the first point of the issue, is already in the current CP2K master (pull request
cp2k/cp2k#6560, keyword `EPS_SYMMETRY`).

## What the pull request changes

- The rotational part follows from the number of rotations that the vibrational analysis removed from the Hessian
  matrix: three (non-linear molecule), two (linear molecule) or none (`FULLY_PERIODIC`: the rotations are among the
  vibrations; the translational part is still that of an ideal gas).
- The vibrational analysis counts a molecule as linear if no atom is further away than 0.1 Angstrom from the
  principal axis of the smallest moment of inertia. Molecular dynamics and the dimer method, which count the rotations
  with the same routine, keep the present test.
- The electronic entropy uses the spin multiplicity of Quickstep.
- Imaginary and zero frequencies are left out of the zero-point energy and the vibrational sums; their number and the
  number of rotations are printed.

## Reference

J. W. Ochterski, "Thermochemistry in Gaussian" (Gaussian, Inc., 2 June 2000, updated 30 November 2022),
https://gaussian.com/thermo/, sections 2.1 to 2.4; the paper gives for each formula the equation of D. A. McQuarrie
and J. D. Simon, "Molecular Thermodynamics" (1999) it is taken from. With the gas constant R, the temperature T, the
pressure p, the molecular mass m, the principal moments of inertia I_A, I_B, I_C, the rotational symmetry number
sigma (order of the rotational subgroup of the point group), the spin multiplicity 2S+1 and the vibrational
wavenumbers nu_k, x_k = h c nu_k / (k_B T):

- translation: q_t = (2 pi m k_B T / h^2)^(3/2) k_B T / p, S_t = R (ln q_t + 5/2), E_t = 3/2 RT, C_t = 3/2 R
- electrons: S_e = R ln(2S+1)
- rotation, linear molecule (moment of inertia I): q_r = 8 pi^2 I k_B T / (sigma h^2), S_r = R (ln q_r + 1),
  E_r = RT, C_r = R
- rotation, non-linear molecule: q_r = sqrt(pi) / sigma * (8 pi^2 k_B T / h^2)^(3/2) * sqrt(I_A I_B I_C),
  S_r = R (ln q_r + 3/2), E_r = 3/2 RT, C_r = 3/2 R
- rotation, single atom: q_r = 1, S_r = E_r = C_r = 0
- vibration, sum over the real modes only (modes with imaginary frequency are ignored):
  S_v = R sum_k [x_k / (exp(x_k) - 1) - ln(1 - exp(-x_k))], E_v = RT sum_k x_k [1/2 + 1/(exp(x_k) - 1)],
  C_v = R sum_k x_k^2 exp(x_k) / (exp(x_k) - 1)^2
- printed by CP2K: entropy S = S_t + S_e + S_r + S_v; enthalpy correction H-U = E_t + RT + E_r + E_v;
  Gibbs energy correction = (H-U) - T S; heat capacity = C_t + R + C_r + C_v

`make_table.py` evaluates these formulas with CODATA 2018 constants from the optimised geometry and the atomic masses
of CP2K (moments of inertia), the symmetry number of the known point group of the molecule, the spin multiplicity of
the input, and the vibrational frequencies printed in the same CP2K output. So the comparison tests the
thermochemistry formulas and the number of vibrations, not the frequencies themselves. For the `FULLY_PERIODIC` case
the reference has no rotational part: the three rotations are among the printed frequencies and are counted there.

A printed value counts as right if it agrees with the reference within 0.01 J/(mol K) (entropy, heat capacity) or
0.01 kJ/mol (enthalpy and Gibbs energy correction). A case counts as right if CP2K prints the expected number of
vibrational frequencies (3N-6 for a non-linear molecule, 3N-5 for a linear one) and all four quantities are right.
Where a linear molecule is printed with 3N-6 frequencies, the reference takes the frequencies of the exactly linear
case of the same molecule.

## Test set

37 cases were fixed in `make_inputs.py` before the first run. Thirteen cases with linear molecules and ten short
molecular dynamics runs were added on 22 December 2026 after two reviews (see below); nothing was removed. GFN1-xTB,
one molecule in a non-periodic cell of 15 Angstrom (30 Angstrom for C16H2), geometry optimisation followed by the
vibrational analysis (`DX 0.001`), 2 MPI ranks, default temperature 273.15 K and pressure 101325 Pa unless stated.

- 14 non-linear molecules (H2O, NH3, CH4, C2H4, H2O2, benzene, cyclopropane, methanol, formaldehyde, H2S, SF6, HOCl,
  ethane, allene): asymmetric, symmetric and spherical tops, symmetry numbers 1 to 24, some rotated so that no bond
  lies along a Cartesian axis
- 5 cases at another temperature or pressure (H2O at 298.15 K, 1000 K and 1 bar, benzene at 500 K, CO2 at 1000 K)
- 3 non-linear molecules (H2O, NH3, benzene) started from a randomly distorted geometry (fixed seed) and optimised
  with the default convergence thresholds of CP2K, as a user would have them
- 2 open-shell molecules (CH3 radical, doublet; O2, triplet)
- 1 transition state (planar NH3, one imaginary frequency)
- 9 linear molecules (H2, N2, CO, CO2, HCN, C2H2, N2O, HF, HCl)
- 2 single atoms (He, Ar)
- 1 H2O molecule in a periodic cell of 4 Angstrom with `FULLY_PERIODIC`
- 9 nearly linear cases, added after the first review: HCN, C2H2 and CO2, none along a Cartesian axis, each (a) with
  the tightly optimised geometry rounded to six decimals (Angstrom), (b) rounded to three decimals, (c) optimised from
  a randomly distorted start (fixed seed) with the default convergence thresholds. CO2 with rounded coordinates stays
  exactly linear, because the rounded coordinates of the two O atoms are still mirror images of each other.
- 4 polyyne cases, added after the second review: C8H2 (11 Angstrom) and C16H2 (21 Angstrom), each exactly linear and
  optimised from a distorted start with the default thresholds. Their softest bending vibrations (59 and 15 cm^-1)
  leave the atoms further away from the axis after such an optimisation than in the small molecules.
- 10 molecular dynamics runs of 10 steps (`cases_molecular_dynamics/`), because the routine that counts the rotations
  also gives the number of degrees of freedom of molecular dynamics: H2O (NVT, NVE), benzene, H2O + CO2, exactly linear
  HCN, HCN rounded to three decimals (NVT, NVE), C2H2 rounded to six decimals, and H2O and the rounded HCN in a periodic
  cell.

The run with other values of `EPS_SYMMETRY` (1.0E-3, 1.0E-2, 1.0E-1; all molecules) was added after the first
results, when the cases with default optimisation thresholds printed the symmetry number 1.

## Result

All numbers are in `table_all_cases.md` (written by `make_table.py`). Of the 48 cases with a molecule (23
non-linear, 24 linear, one with `FULLY_PERIODIC`) the number of vibrations and all four printed quantities are right in

| build | all 48 | 23 non-linear | 24 linear | `FULLY_PERIODIC` |
|---|---|---|---|---|
| current CP2K master | 14 | 0 | 14 | 0 |
| pull request | 42 | 20 | 21 | 1 |

- The six cases that are not right with the pull request are the molecules optimised with the default thresholds
  whose symmetry number is printed as 1 (H2O, NH3, benzene, C2H2, C8H2, C16H2; see below).
- Linear molecules: the current CP2K master is right for the exactly linear ones except triplet O2 (spin
  multiplicity) and wrong for the nine nearly linear ones that lose a bending vibration (see "Nearly linear
  molecules").
- For the transition state the output has the line "Imaginary or zero frequencies left out: 1" in the
  thermochemistry block.
- Single atoms: CP2K prints no thermochemistry for a single atom ("No further vibrational info. Detected a single
  atom"), with and without the pull request. They are listed in the table and not counted.

Where the deviation of the current CP2K master comes from (table "Rotational part and origin of the entropy
deviation" of `table_all_cases.md`):

- (a) linear formula for a non-linear molecule: -15 to -41 J/(mol K) in the entropy, exactly the difference between
  the two formulas above for all 23 non-linear cases; -RT/2 in the enthalpy correction (-1.14 kJ/mol at 273.15 K),
  -R/2 in the heat capacity; +3 to +10 kJ/mol in the Gibbs energy correction at 273.15 K, +16.5 kJ/mol for benzene
  at 500 K.
- (b) symmetry number: zero for all molecules optimised tightly. For six molecules optimised with the default
  thresholds CP2K prints the symmetry number 1 instead of 2, 3, 12, 2, 2 and 2; the entropy is then too large by
  R ln(sigma) (5.8, 9.1, 20.7, 5.8, 5.8 and 5.8 J/(mol K)), with and without the pull request.
- (c) rest: -R ln 2 for the CH3 radical and -R ln 3 for triplet O2 (spin multiplicity), NaN for the transition
  state, -Infinity with `FULLY_PERIODIC`, the missing bending vibration of the nearly linear cases; zero for
  all other cases, so no error in units or constants was found.

## Nearly linear molecules

- Vibrational analysis (table "Number of removed rotations and of vibrational frequencies"): with the pull request
  nine nearly linear cases (HCN and C2H2 rounded to six and to three decimals and from a distorted start; CO2, C8H2
  and C16H2 from a distorted start) have two instead of three removed rotations and 3N-5 instead of 3N-6 vibrations;
  the second bending vibration is back (HCN with six decimals: 769.9 cm^-1 -> 769.9 and 769.9 cm^-1). For the other
  41 cases (all non-linear molecules, all exactly linear ones, the single atoms, `FULLY_PERIODIC`) all printed
  frequencies, intensities, reduced masses and force constants are the same to all digits with the current CP2K
  master and with the pull request (`table_printed_frequencies.md`).
- Molecular dynamics (`table_molecular_dynamics.md`): the pull request does not change the count of the rotations
  in molecular dynamics. Time, kinetic energy, temperature, potential energy and conserved quantity of all steps are
  the same to all digits in 10 of 10 runs, also for the nearly linear molecules.

### Why a distance and not a threshold on the moments of inertia

`table_nearly_linear_molecules.md` (written by `make_table_nearly_linear_molecules.py`) lists, for linear molecules
whose atoms are displaced at random, for thin non-linear molecules and for the geometries of the test set, the
smallest moment of inertia, its ratio to the largest one, and the largest distance of an atom from the principal axis
of the smallest moment.

| quantity | linear, every coordinate displaced at random by up to 0.001 / 0.01 / 0.05 Angstrom | linear, the nine nearly linear cases of the test set | thin non-linear molecules (without the three bent CO2) |
|---|---|---|---|
| smallest moment [a.u.] | up to 4.8 / 482 / 12100 | 5.7E-9 to 243 | 3800 (HNCO) and more |
| smallest / largest moment | up to 1.0E-6 / 1.1E-4 / 3.0E-3 | up to 1.2E-5 | 2.0E-6 (H2C80), 1.6E-5 (H2C40), 4.9E-5 (H3C-(C≡C)20-CH3), 5.1E-4 (n-C80H162) and more |
| largest distance from the axis [Angstrom] | up to 0.003 / 0.03 / 0.15 | up to 0.030 (C16H2), 0.025 (C8H2), 0.0012 (others) | 0.69 (HNCO) to 1.70 |

- The ratio of the moments does not separate the two groups: a long thin non-linear molecule (H2C40: 1.6E-5) has a
  smaller ratio than a short linear molecule displaced by 0.01 Angstrom (1.1E-4), because the largest moment grows
  with the square of the length. A threshold of 1.0E-4 would make H2C40, H2C80 and the dimethyl polyyne linear.
- The smallest moment alone does not separate them either once the linear molecule is long (C80H2 displaced by
  0.01 Angstrom: 482 a.u.; by 0.05 Angstrom: 12100 a.u., more than HNCO).
- The largest distance of an atom from the axis does not depend on the length or the mass of the molecule: at most
  0.03 Angstrom for displacements of 0.01 Angstrom and for the linear molecules optimised with the default thresholds,
  at least 0.69 Angstrom for the thin non-linear molecules and 0.5 Angstrom for H2O. The pull request takes
  0.1 Angstrom: a factor 3 above the first and a factor 5 below the second. CO2 bent to 175, 170 and 160 degrees has
  0.037, 0.074 and 0.147 Angstrom, so a molecule bent by about 10 degrees or less still counts as linear.

## Symmetry number and `EPS_SYMMETRY`

Table "Printed symmetry number for other values of EPS_SYMMETRY" in `table_all_cases.md` (pull request; the pull
request does not change how the symmetry number is found). For the molecules optimised with tight thresholds the
printed symmetry number is right at the default 1.0E-4 and stays the same at 1.0E-3, 1.0E-2 and 1.0E-1 (also for the
molecules of low symmetry: H2O2 2, methanol 1, HOCl 1, pyramidal NH3 3). It depends on `EPS_SYMMETRY` for the
molecules optimised with the default thresholds of the geometry optimisation and for C2H2 with coordinates rounded
to three decimals:

| case | point group | sigma | 1.0E-4 (default) | 1.0E-3 | 1.0E-2 | 1.0E-1 |
|---|---|---|---|---|---|---|
| h2o_distorted_start | C2v | 2 | 1 | 2 | 2 | 2 |
| nh3_distorted_start | C3v | 3 | 1 | 3 | 3 | 3 |
| benzene_distorted_start | D6h | 12 | 1 | 1 | 4 | 12 |
| c2h2_distorted_start | Dinfh | 2 | 1 | 1 | 2 | 2 |
| c8h2_distorted_start | Dinfh | 2 | 1 | 1 | 20 | 40 |
| c16h2_distorted_start | Dinfh | 2 | 1 | 1 | 1 | 40 |
| c2h2_rounded_3_decimals | Dinfh | 2 | 2 | 20 | 2 | 2 |

So a geometry from a default geometry optimisation needs a larger `EPS_SYMMETRY` than the default to get the right
symmetry number, and a larger value can give a symmetry number that is neither 1 nor the one of the point group
(benzene 4; linear molecules 20 or 40). This is not part of the pull request, which does not change `EPS_SYMMETRY`
or its default. With `FULLY_PERIODIC` the symmetry number is printed (2 for H2O) but not used, because there is no
rotational part.

## Regtests

The regtests of the eleven folders with a vibrational analysis, a dimer-method run or molecular dynamics of a nearly
linear molecule (`xTB/regtest-4`, `QS/regtest-gpw-2-1`, `QS/regtest-gpw-2-3`, `QS/regtest-gpw-9`,
`QS/regtest-ot-1-vib`, `QS/regtest-stda-force-4`, `SE/regtest`, `Fist/regtest-3`, `Fist/regtest-5-vib`,
`Fist/regtest-opt`, `Fist/regtest-solid-state-dimer`; 275 tests) give the same values with both builds, except the
four tests added by the pull request (`regtests/`: the two logs and the lists of values).

## Files

- `make_inputs.py`: the test set and all inputs (`cases/<name>/geo_opt.inp`, `vib.inp`, `vib_eps_symmetry_<value>.inp`,
  `cases_molecular_dynamics/<name>/md.inp`)
- `run_all.sh`: runs the geometry optimisations and the vibrational analyses; `run_molecular_dynamics.sh`: the
  molecular dynamics runs
- `cases/<name>/`: inputs and outputs. `optimised_geometry.coord` is the last step of the geometry optimisation
  (rounded where the case says so; then `optimised_geometry_before_rounding.coord` is the unrounded one) and is
  included by `vib.inp`. CP2K outputs: `vib_current_master.out`, `vib_pull_request.out`, and for nine nearly linear
  cases `vib_thermochemistry_fix_alone.out` (an earlier state of the pull request without the test for nearly linear
  molecules). `vib_*.rotational_info`: the lines with the moments of inertia and the number of removed rotations from
  the output of the first replica.
- `cases_molecular_dynamics/<name>/`: `md.inp`, `md_<build>.out`, `md_<build>.ener`
- `make_table.py`, `table_all_cases.md`: reference formulas and the table of all test cases
- `make_table_molecular_dynamics.py`, `table_molecular_dynamics.md`
- `make_table_printed_frequencies.py`, `table_printed_frequencies.md`: are the printed frequencies of the two builds
  the same to all digits
- `make_table_nearly_linear_molecules.py`, `table_nearly_linear_molecules.md`
- `regtests/`: logs and lists of values of the regtests of the eleven folders named above, both builds
- `neutral_paths.py`: replaced the account name and the folders of the cluster in all outputs by `user` and
  `/scratch/...`

## How to rerun

```
python3 make_inputs.py
./run_all.sh geo_opt        <cp2k.psmp of the current CP2K master> <CP2K data folder>
./run_all.sh current_master <cp2k.psmp of the current CP2K master> <CP2K data folder>
./run_all.sh pull_request   <cp2k.psmp of the pull request>        <CP2K data folder>
./run_all.sh eps_symmetry   <cp2k.psmp of the pull request>        <CP2K data folder>
./run_molecular_dynamics.sh current_master <cp2k.psmp of the current CP2K master> <CP2K data folder>
./run_molecular_dynamics.sh pull_request   <cp2k.psmp of the pull request>        <CP2K data folder>
python3 make_table.py
python3 make_table_molecular_dynamics.py
python3 make_table_printed_frequencies.py
python3 make_table_nearly_linear_molecules.py
```

About one hour in total on 2 cores.

## Versions

- Current CP2K master: commit a959cb8435 (23 December 2026), release build, GCC 14.3, OpenMPI, psmp. Pull request: the
  same commit with the change, same build settings. Both run on the same login node of the cluster Otus (PC2
  Paderborn), 2 MPI ranks, 1 thread; between two login nodes the last digits of the frequencies differ.
- The geometry optimisations were run with the CP2K master of 22 December 2026 (commit 45d27ec), and the nine
  outputs `vib_thermochemistry_fix_alone.out` with commit 8adba979b5 plus an earlier state of the change.
