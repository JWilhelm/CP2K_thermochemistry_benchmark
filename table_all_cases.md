# Table of all test cases

Written by make_table.py. Reference = rigid-rotor harmonic-oscillator formulas of README.md, evaluated
by make_table.py from the optimised geometry, the atomic masses of CP2K, the rotational symmetry number
of the point group, the spin multiplicity and the vibrational frequencies printed in the same output.
A printed value counts as right if it agrees with the reference within 0.01 J/(mol K) or 0.01 kJ/mol.
A case counts as right if CP2K prints the expected number of vibrational frequencies (3N-6 for a
non-linear molecule, 3N-5 for a linear one) and all four printed quantities are right. If a linear
molecule is printed with 3N-6 frequencies, one bending vibration is missing; the reference then takes
the frequencies of the exactly linear case of the same molecule (current CP2K master).
The reference of a build is evaluated with the frequencies printed by this build. The column 'reference'
shows the one of the current CP2K master; where the reference of another build differs from it (cases in
which the pull request brings back a bending vibration), it is given in brackets behind the deviation.

## Counts

- current CP2K master: all four printed quantities right in 14 of 48 cases with a molecule. Not right: h2o, nh3, ch4, c2h4, h2o2, benzene, cyclopropane, methanol, formaldehyde, h2s, sf6, hocl, ethane, allene, h2o_298K, h2o_1000K, h2o_1bar, benzene_500K, h2o_distorted_start, nh3_distorted_start, benzene_distorted_start, ch3_radical, o2_triplet, nh3_planar_transition_state, h2o_fully_periodic, hcn_rounded_6_decimals, hcn_rounded_3_decimals, hcn_distorted_start, c2h2_rounded_6_decimals, c2h2_rounded_3_decimals, c2h2_distorted_start, co2_distorted_start, c8h2_distorted_start, c16h2_distorted_start.
  - non-linear: right in 0 of 23
  - linear: right in 14 of 24
  - rotations kept: right in 0 of 1
- pull request: all four printed quantities right in 42 of 48 cases with a molecule. Not right: h2o_distorted_start, nh3_distorted_start, benzene_distorted_start, c2h2_distorted_start, c8h2_distorted_start, c16h2_distorted_start.
  - non-linear: right in 20 of 23
  - linear: right in 21 of 24
  - rotations kept: right in 1 of 1
- Single atoms (he_atom, ar_atom): CP2K prints no thermochemistry for a single atom, with and without the pull request; these cases are listed but not counted.

- pull request without the test for nearly linear molecules (run for the 9 nearly linear cases only): right in 2 of 9.

## Number of removed rotations and of vibrational frequencies

| case | rotor | atoms | frequencies expected | current CP2K master: rotations removed / frequencies printed | pull request: rotations removed / frequencies printed | pull request without the test for nearly linear molecules: rotations removed / frequencies printed |
|---|---|---|---|---|---|---|
| h2o | non-linear | 3 | 3 | 3 / 3 | 3 / 3 | not run |
| nh3 | non-linear | 4 | 6 | 3 / 6 | 3 / 6 | not run |
| ch4 | non-linear | 5 | 9 | 3 / 9 | 3 / 9 | not run |
| c2h4 | non-linear | 6 | 12 | 3 / 12 | 3 / 12 | not run |
| h2o2 | non-linear | 4 | 6 | 3 / 6 | 3 / 6 | not run |
| benzene | non-linear | 12 | 30 | 3 / 30 | 3 / 30 | not run |
| cyclopropane | non-linear | 9 | 21 | 3 / 21 | 3 / 21 | not run |
| methanol | non-linear | 6 | 12 | 3 / 12 | 3 / 12 | not run |
| formaldehyde | non-linear | 4 | 6 | 3 / 6 | 3 / 6 | not run |
| h2s | non-linear | 3 | 3 | 3 / 3 | 3 / 3 | not run |
| sf6 | non-linear | 7 | 15 | 3 / 15 | 3 / 15 | not run |
| hocl | non-linear | 3 | 3 | 3 / 3 | 3 / 3 | not run |
| ethane | non-linear | 8 | 18 | 3 / 18 | 3 / 18 | not run |
| allene | non-linear | 7 | 15 | 3 / 15 | 3 / 15 | not run |
| h2o_298K | non-linear | 3 | 3 | 3 / 3 | 3 / 3 | not run |
| h2o_1000K | non-linear | 3 | 3 | 3 / 3 | 3 / 3 | not run |
| h2o_1bar | non-linear | 3 | 3 | 3 / 3 | 3 / 3 | not run |
| benzene_500K | non-linear | 12 | 30 | 3 / 30 | 3 / 30 | not run |
| co2_1000K | linear | 3 | 4 | 2 / 4 | 2 / 4 | not run |
| h2o_distorted_start | non-linear | 3 | 3 | 3 / 3 | 3 / 3 | not run |
| nh3_distorted_start | non-linear | 4 | 6 | 3 / 6 | 3 / 6 | not run |
| benzene_distorted_start | non-linear | 12 | 30 | 3 / 30 | 3 / 30 | not run |
| ch3_radical | non-linear | 4 | 6 | 3 / 6 | 3 / 6 | not run |
| o2_triplet | linear | 2 | 1 | 2 / 1 | 2 / 1 | not run |
| nh3_planar_transition_state | non-linear | 4 | 6 | 3 / 6 | 3 / 6 | not run |
| h2 | linear | 2 | 1 | 2 / 1 | 2 / 1 | not run |
| n2 | linear | 2 | 1 | 2 / 1 | 2 / 1 | not run |
| co | linear | 2 | 1 | 2 / 1 | 2 / 1 | not run |
| co2 | linear | 3 | 4 | 2 / 4 | 2 / 4 | not run |
| hcn | linear | 3 | 4 | 2 / 4 | 2 / 4 | not run |
| c2h2 | linear | 4 | 7 | 2 / 7 | 2 / 7 | not run |
| n2o | linear | 3 | 4 | 2 / 4 | 2 / 4 | not run |
| hf | linear | 2 | 1 | 2 / 1 | 2 / 1 | not run |
| hcl | linear | 2 | 1 | 2 / 1 | 2 / 1 | not run |
| he_atom | atom | 1 | 0 | 0 / 0 | 0 / 0 | not run |
| ar_atom | atom | 1 | 0 | 0 / 0 | 0 / 0 | not run |
| h2o_fully_periodic | rotations kept | 3 | 6 | 0 / 6 | 0 / 6 | not run |
| hcn_rounded_6_decimals | linear | 3 | 4 | 3 / 3 | 2 / 4 | 3 / 3 |
| hcn_rounded_3_decimals | linear | 3 | 4 | 3 / 3 | 2 / 4 | 3 / 3 |
| hcn_distorted_start | linear | 3 | 4 | 3 / 3 | 2 / 4 | 3 / 3 |
| c2h2_rounded_6_decimals | linear | 4 | 7 | 3 / 6 | 2 / 7 | 3 / 6 |
| c2h2_rounded_3_decimals | linear | 4 | 7 | 3 / 6 | 2 / 7 | 3 / 6 |
| c2h2_distorted_start | linear | 4 | 7 | 3 / 6 | 2 / 7 | 3 / 6 |
| co2_rounded_6_decimals | linear | 3 | 4 | 2 / 4 | 2 / 4 | 2 / 4 |
| co2_rounded_3_decimals | linear | 3 | 4 | 2 / 4 | 2 / 4 | 2 / 4 |
| co2_distorted_start | linear | 3 | 4 | 3 / 3 | 2 / 4 | 3 / 3 |
| c8h2 | linear | 10 | 25 | 2 / 25 | 2 / 25 | not run |
| c8h2_distorted_start | linear | 10 | 25 | 3 / 24 | 2 / 25 | not run |
| c16h2 | linear | 18 | 49 | 2 / 49 | 2 / 49 | not run |
| c16h2_distorted_start | linear | 18 | 49 | 3 / 48 | 2 / 49 | not run |

## Entropy [J/(mol K)]

| case | rotor | T [K] | reference | current CP2K master | deviation | pull request | deviation | pull request without the test for nearly linear molecules | deviation |
|---|---|---|---|---|---|---|---|---|---|
| h2o | non-linear | 273.15 | 185.558 | 170.486 | -15.073 | 185.559 | 0.000 | not run | - |
| nh3 | non-linear | 273.15 | 189.171 | 170.137 | -19.034 | 189.171 | 0.000 | not run | - |
| ch4 | non-linear | 273.15 | 182.898 | 159.119 | -23.779 | 182.898 | 0.000 | not run | - |
| c2h4 | non-linear | 273.15 | 215.479 | 192.202 | -23.277 | 215.479 | 0.000 | not run | - |
| h2o2 | non-linear | 273.15 | 227.254 | 206.565 | -20.688 | 227.254 | 0.000 | not run | - |
| benzene | non-linear | 273.15 | 264.271 | 229.559 | -34.711 | 264.271 | 0.000 | not run | - |
| cyclopropane | non-linear | 273.15 | 232.066 | 201.677 | -30.388 | 232.066 | 0.000 | not run | - |
| methanol | non-linear | 273.15 | 234.588 | 210.038 | -24.550 | 234.588 | 0.000 | not run | - |
| formaldehyde | non-linear | 273.15 | 215.318 | 194.594 | -20.724 | 215.318 | 0.000 | not run | - |
| h2s | non-linear | 273.15 | 202.224 | 183.924 | -18.300 | 202.224 | 0.000 | not run | - |
| sf6 | non-linear | 273.15 | 298.373 | 257.453 | -40.920 | 298.373 | 0.000 | not run | - |
| hocl | non-linear | 273.15 | 232.894 | 215.019 | -17.875 | 232.894 | 0.000 | not run | - |
| ethane | non-linear | 273.15 | 224.411 | 197.765 | -26.646 | 224.411 | 0.000 | not run | - |
| allene | non-linear | 273.15 | 239.980 | 215.927 | -24.052 | 239.980 | 0.000 | not run | - |
| h2o_298K | non-linear | 298.15 | 188.498 | 173.062 | -15.437 | 188.499 | 0.000 | not run | - |
| h2o_1000K | non-linear | 1000.00 | 232.787 | 212.320 | -20.468 | 232.788 | 0.000 | not run | - |
| h2o_1bar | non-linear | 273.15 | 185.668 | 170.595 | -15.073 | 185.668 | 0.000 | not run | - |
| benzene_500K | non-linear | 500.00 | 328.937 | 291.712 | -37.225 | 328.937 | 0.001 | not run | - |
| co2_1000K | linear | 1000.00 | 268.955 | 268.956 | 0.000 | 268.956 | 0.000 | not run | - |
| h2o_distorted_start | non-linear | 273.15 | 185.562 | 176.250 | -9.311 | 191.325 | 5.763 | not run | - |
| nh3_distorted_start | non-linear | 273.15 | 189.173 | 179.267 | -9.906 | 198.307 | 9.135 | not run | - |
| benzene_distorted_start | non-linear | 273.15 | 264.268 | 250.217 | -14.051 | 284.929 | 20.661 | not run | - |
| ch3_radical | non-linear | 273.15 | 192.476 | 168.299 | -24.177 | 192.476 | 0.000 | not run | - |
| o2_triplet | linear | 273.15 | 202.396 | 193.262 | -9.134 | 202.397 | 0.000 | not run | - |
| nh3_planar_transition_state | non-linear | 273.15 | 182.764 | NaN | NaN | 182.764 | 0.000 | not run | - |
| h2 | linear | 273.15 | 128.213 | 128.214 | 0.000 | 128.214 | 0.000 | not run | - |
| n2 | linear | 273.15 | 188.920 | 188.921 | 0.000 | 188.921 | 0.000 | not run | - |
| co | linear | 273.15 | 194.899 | 194.899 | 0.000 | 194.899 | 0.000 | not run | - |
| co2 | linear | 273.15 | 210.550 | 210.550 | 0.000 | 210.550 | 0.000 | not run | - |
| hcn | linear | 273.15 | 198.057 | 198.057 | 0.000 | 198.057 | 0.000 | not run | - |
| c2h2 | linear | 273.15 | 197.233 | 197.234 | 0.000 | 197.234 | 0.000 | not run | - |
| n2o | linear | 273.15 | 216.831 | 216.831 | 0.000 | 216.831 | 0.000 | not run | - |
| hf | linear | 273.15 | 171.113 | 171.113 | 0.000 | 171.113 | 0.000 | not run | - |
| hcl | linear | 273.15 | 183.967 | 183.967 | 0.000 | 183.967 | 0.000 | not run | - |
| he_atom | atom | 273.15 | 124.223 | not printed | - | not printed | - | not run | - |
| ar_atom | atom | 273.15 | 152.916 | not printed | - | not printed | - | not run | - |
| h2o_fully_periodic | rotations kept | 273.15 | 164.040 | -Infinity | -Infinity | 164.041 | 0.000 | not run | - |
| hcn_rounded_6_decimals | linear | 273.15 | 198.057 | 197.317 | -0.740 | 198.057 | 0.000 | 100.891 | -97.166 |
| hcn_rounded_3_decimals | linear | 273.15 | 198.051 | 197.313 | -0.738 | 198.054 | 0.000 (reference 198.054) | 150.645 | -47.405 |
| hcn_distorted_start | linear | 273.15 | 198.056 | 197.318 | -0.739 | 198.059 | 0.000 (reference 198.058) | 151.226 | -46.830 |
| c2h2_rounded_6_decimals | linear | 273.15 | 197.233 | 195.315 | -1.918 | 197.233 | 0.000 | 100.005 | -97.228 |
| c2h2_rounded_3_decimals | linear | 273.15 | 197.235 | 195.287 | -1.948 | 197.185 | 0.000 (reference 197.184) | 163.091 | -34.144 |
| c2h2_distorted_start | linear | 273.15 | 197.233 | 201.447 | 4.214 | 202.994 | 5.763 (reference 197.230) | 166.032 | -31.201 |
| co2_rounded_6_decimals | linear | 273.15 | 210.550 | 210.550 | 0.000 | 210.550 | 0.000 | 210.550 | 0.000 |
| co2_rounded_3_decimals | linear | 273.15 | 210.553 | 210.554 | 0.000 | 210.554 | 0.000 | 210.554 | 0.000 |
| co2_distorted_start | linear | 273.15 | 210.550 | 209.197 | -1.353 | 210.550 | 0.000 | 151.959 | -58.591 |
| c8h2 | linear | 273.15 | 343.446 | 343.447 | 0.001 | 343.447 | 0.001 | not run | - |
| c8h2_distorted_start | linear | 273.15 | 343.445 | 331.116 | -12.329 | 349.237 | 5.764 (reference 343.473) | not run | - |
| c16h2 | linear | 273.15 | 535.965 | 535.966 | 0.001 | 535.966 | 0.001 | not run | - |
| c16h2_distorted_start | linear | 273.15 | 535.962 | 517.528 | -18.435 | 543.503 | 5.764 (reference 537.739) | not run | - |

## Enthalpy correction H-U [kJ/mol]

| case | rotor | T [K] | reference | current CP2K master | deviation | pull request | deviation | pull request without the test for nearly linear molecules | deviation |
|---|---|---|---|---|---|---|---|---|---|
| h2o | non-linear | 273.15 | 62.344 | 61.209 | -1.136 | 62.344 | 0.000 | not run | - |
| nh3 | non-linear | 273.15 | 98.091 | 96.955 | -1.136 | 98.091 | 0.000 | not run | - |
| ch4 | non-linear | 273.15 | 126.390 | 125.255 | -1.136 | 126.390 | 0.000 | not run | - |
| c2h4 | non-linear | 273.15 | 140.261 | 139.125 | -1.136 | 140.261 | 0.000 | not run | - |
| h2o2 | non-linear | 273.15 | 77.167 | 76.031 | -1.136 | 77.167 | 0.000 | not run | - |
| benzene | non-linear | 273.15 | 268.017 | 266.882 | -1.136 | 268.017 | 0.000 | not run | - |
| cyclopropane | non-linear | 273.15 | 220.458 | 219.323 | -1.136 | 220.458 | 0.000 | not run | - |
| methanol | non-linear | 273.15 | 141.841 | 140.706 | -1.136 | 141.841 | 0.000 | not run | - |
| formaldehyde | non-linear | 273.15 | 77.945 | 76.809 | -1.136 | 77.945 | 0.000 | not run | - |
| h2s | non-linear | 273.15 | 48.555 | 47.420 | -1.136 | 48.555 | 0.000 | not run | - |
| sf6 | non-linear | 273.15 | 62.475 | 61.340 | -1.136 | 62.475 | 0.000 | not run | - |
| hocl | non-linear | 273.15 | 42.386 | 41.250 | -1.136 | 42.386 | 0.000 | not run | - |
| ethane | non-linear | 273.15 | 204.896 | 203.760 | -1.136 | 204.896 | 0.000 | not run | - |
| allene | non-linear | 273.15 | 151.908 | 150.773 | -1.136 | 151.908 | 0.000 | not run | - |
| h2o_298K | non-linear | 298.15 | 63.184 | 61.944 | -1.239 | 63.184 | 0.000 | not run | - |
| h2o_1000K | non-linear | 1000.00 | 89.414 | 85.257 | -4.157 | 89.414 | 0.000 | not run | - |
| h2o_1bar | non-linear | 273.15 | 62.344 | 61.209 | -1.136 | 62.344 | 0.000 | not run | - |
| benzene_500K | non-linear | 500.00 | 293.016 | 290.937 | -2.079 | 293.016 | 0.000 | not run | - |
| co2_1000K | linear | 1000.00 | 74.331 | 74.331 | 0.000 | 74.331 | 0.000 | not run | - |
| h2o_distorted_start | non-linear | 273.15 | 62.332 | 61.196 | -1.136 | 62.332 | 0.000 | not run | - |
| nh3_distorted_start | non-linear | 273.15 | 98.074 | 96.938 | -1.136 | 98.074 | 0.000 | not run | - |
| benzene_distorted_start | non-linear | 273.15 | 268.012 | 266.877 | -1.136 | 268.012 | 0.000 | not run | - |
| ch3_radical | non-linear | 273.15 | 85.505 | 84.370 | -1.136 | 85.505 | 0.000 | not run | - |
| o2_triplet | linear | 273.15 | 18.453 | 18.453 | 0.000 | 18.453 | 0.000 | not run | - |
| nh3_planar_transition_state | non-linear | 273.15 | 93.225 | 97.223 | 3.998 | 93.225 | 0.000 | not run | - |
| h2 | linear | 273.15 | 37.871 | 37.871 | 0.000 | 37.871 | 0.000 | not run | - |
| n2 | linear | 273.15 | 22.169 | 22.169 | 0.000 | 22.169 | 0.000 | not run | - |
| co | linear | 273.15 | 21.353 | 21.353 | 0.000 | 21.353 | 0.000 | not run | - |
| co2 | linear | 273.15 | 40.314 | 40.314 | 0.000 | 40.314 | 0.000 | not run | - |
| hcn | linear | 273.15 | 50.783 | 50.783 | 0.000 | 50.783 | 0.000 | not run | - |
| c2h2 | linear | 273.15 | 78.769 | 78.769 | 0.000 | 78.769 | 0.000 | not run | - |
| n2o | linear | 273.15 | 39.024 | 39.024 | 0.000 | 39.024 | 0.000 | not run | - |
| hf | linear | 273.15 | 30.897 | 30.897 | 0.000 | 30.897 | 0.000 | not run | - |
| hcl | linear | 273.15 | 24.939 | 24.939 | 0.000 | 24.939 | 0.000 | not run | - |
| he_atom | atom | 273.15 | 5.678 | not printed | - | not printed | - | not run | - |
| ar_atom | atom | 273.15 | 5.678 | not printed | - | not printed | - | not run | - |
| h2o_fully_periodic | rotations kept | 273.15 | 66.704 | 68.976 | 2.271 | 66.704 | 0.000 | not run | - |
| hcn_rounded_6_decimals | linear | 273.15 | 50.783 | 46.015 | -4.767 | 50.783 | 0.000 | 47.151 | -3.632 |
| hcn_rounded_3_decimals | linear | 273.15 | 50.783 | 46.043 | -4.740 | 50.808 | 0.000 (reference 50.808) | 47.178 | -3.604 |
| hcn_distorted_start | linear | 273.15 | 50.783 | 46.018 | -4.765 | 50.784 | 0.000 (reference 50.784) | 47.153 | -3.629 |
| c2h2_rounded_6_decimals | linear | 273.15 | 78.769 | 75.118 | -3.651 | 78.769 | 0.000 | 76.253 | -2.516 |
| c2h2_rounded_3_decimals | linear | 273.15 | 78.769 | 75.102 | -3.668 | 78.765 | 0.000 (reference 78.765) | 76.237 | -2.532 |
| c2h2_distorted_start | linear | 273.15 | 78.769 | 74.488 | -4.281 | 78.770 | 0.000 (reference 78.770) | 75.624 | -3.145 |
| co2_rounded_6_decimals | linear | 273.15 | 40.314 | 40.314 | 0.000 | 40.314 | 0.000 | 40.314 | 0.000 |
| co2_rounded_3_decimals | linear | 273.15 | 40.320 | 40.320 | 0.000 | 40.320 | 0.000 | 40.320 | 0.000 |
| co2_distorted_start | linear | 273.15 | 40.314 | 36.270 | -4.043 | 40.313 | 0.000 (reference 40.313) | 37.406 | -2.908 |
| c8h2 | linear | 273.15 | 167.293 | 167.293 | 0.000 | 167.293 | 0.000 | not run | - |
| c8h2_distorted_start | linear | 273.15 | 167.293 | 165.003 | -2.290 | 167.294 | 0.000 (reference 167.294) | not run | - |
| c16h2 | linear | 273.15 | 284.803 | 284.803 | 0.000 | 284.803 | 0.000 | not run | - |
| c16h2_distorted_start | linear | 273.15 | 284.803 | 282.537 | -2.266 | 284.823 | 0.000 (reference 284.823) | not run | - |

## Gibbs energy correction [kJ/mol]

| case | rotor | T [K] | reference | current CP2K master | deviation | pull request | deviation | pull request without the test for nearly linear molecules | deviation |
|---|---|---|---|---|---|---|---|---|---|
| h2o | non-linear | 273.15 | 11.659 | 14.641 | 2.982 | 11.659 | -0.000 | not run | - |
| nh3 | non-linear | 273.15 | 46.419 | 50.483 | 4.064 | 46.419 | -0.000 | not run | - |
| ch4 | non-linear | 273.15 | 76.432 | 81.791 | 5.360 | 76.432 | -0.000 | not run | - |
| c2h4 | non-linear | 273.15 | 81.402 | 86.625 | 5.223 | 81.402 | -0.000 | not run | - |
| h2o2 | non-linear | 273.15 | 15.092 | 19.608 | 4.516 | 15.092 | -0.000 | not run | - |
| benzene | non-linear | 273.15 | 195.832 | 204.177 | 8.346 | 195.831 | -0.000 | not run | - |
| cyclopropane | non-linear | 273.15 | 157.069 | 164.234 | 7.165 | 157.069 | -0.000 | not run | - |
| methanol | non-linear | 273.15 | 77.764 | 83.334 | 5.570 | 77.764 | -0.000 | not run | - |
| formaldehyde | non-linear | 273.15 | 19.131 | 23.656 | 4.525 | 19.131 | -0.000 | not run | - |
| h2s | non-linear | 273.15 | -6.682 | -2.819 | 3.863 | -6.682 | -0.000 | not run | - |
| sf6 | non-linear | 273.15 | -19.025 | -8.983 | 10.042 | -19.025 | -0.000 | not run | - |
| hocl | non-linear | 273.15 | -21.229 | -17.483 | 3.747 | -21.230 | -0.000 | not run | - |
| ethane | non-linear | 273.15 | 143.598 | 149.741 | 6.143 | 143.598 | -0.000 | not run | - |
| allene | non-linear | 273.15 | 86.358 | 91.792 | 5.434 | 86.358 | -0.000 | not run | - |
| h2o_298K | non-linear | 298.15 | 6.983 | 10.346 | 3.363 | 6.983 | -0.000 | not run | - |
| h2o_1000K | non-linear | 1000.00 | -143.373 | -127.062 | 16.310 | -143.373 | -0.000 | not run | - |
| h2o_1bar | non-linear | 273.15 | 11.629 | 14.611 | 2.982 | 11.629 | -0.000 | not run | - |
| benzene_500K | non-linear | 500.00 | 128.548 | 145.081 | 16.534 | 128.547 | -0.000 | not run | - |
| co2_1000K | linear | 1000.00 | -194.624 | -194.624 | -0.000 | -194.624 | -0.000 | not run | - |
| h2o_distorted_start | non-linear | 273.15 | 11.646 | 13.054 | 1.408 | 10.072 | -1.574 | not run | - |
| nh3_distorted_start | non-linear | 273.15 | 46.401 | 47.972 | 1.570 | 43.906 | -2.495 | not run | - |
| benzene_distorted_start | non-linear | 273.15 | 195.827 | 198.530 | 2.702 | 190.184 | -5.644 | not run | - |
| ch3_radical | non-linear | 273.15 | 32.930 | 38.399 | 5.468 | 32.930 | -0.000 | not run | - |
| o2_triplet | linear | 273.15 | -36.831 | -34.336 | 2.495 | -36.831 | -0.000 | not run | - |
| nh3_planar_transition_state | non-linear | 273.15 | 43.303 | NaN | NaN | 43.303 | -0.000 | not run | - |
| h2 | linear | 273.15 | 2.850 | 2.850 | -0.000 | 2.850 | -0.000 | not run | - |
| n2 | linear | 273.15 | -29.434 | -29.434 | -0.000 | -29.434 | -0.000 | not run | - |
| co | linear | 273.15 | -31.884 | -31.884 | -0.000 | -31.884 | -0.000 | not run | - |
| co2 | linear | 273.15 | -17.198 | -17.198 | -0.000 | -17.198 | -0.000 | not run | - |
| hcn | linear | 273.15 | -3.316 | -3.316 | -0.000 | -3.316 | -0.000 | not run | - |
| c2h2 | linear | 273.15 | 24.895 | 24.895 | -0.000 | 24.895 | -0.000 | not run | - |
| n2o | linear | 273.15 | -20.204 | -20.204 | -0.000 | -20.204 | -0.000 | not run | - |
| hf | linear | 273.15 | -15.842 | -15.842 | -0.000 | -15.842 | -0.000 | not run | - |
| hcl | linear | 273.15 | -25.311 | -25.311 | -0.000 | -25.311 | -0.000 | not run | - |
| he_atom | atom | 273.15 | -28.254 | not printed | - | not printed | - | not run | - |
| ar_atom | atom | 273.15 | -36.091 | not printed | - | not printed | - | not run | - |
| h2o_fully_periodic | rotations kept | 273.15 | 21.897 | Infinity | Infinity | 21.897 | -0.000 | not run | - |
| hcn_rounded_6_decimals | linear | 273.15 | -3.316 | -7.882 | -4.565 | -3.316 | -0.000 | 19.593 | 22.909 |
| hcn_rounded_3_decimals | linear | 273.15 | -3.315 | -7.853 | -4.538 | -3.291 | -0.000 (reference -3.291) | 6.030 | 9.344 |
| hcn_distorted_start | linear | 273.15 | -3.316 | -7.879 | -4.563 | -3.316 | -0.000 | 5.846 | 9.162 |
| c2h2_rounded_6_decimals | linear | 273.15 | 24.895 | 21.767 | -3.127 | 24.895 | -0.000 | 48.937 | 24.042 |
| c2h2_rounded_3_decimals | linear | 273.15 | 24.894 | 21.759 | -3.135 | 24.904 | -0.000 (reference 24.904) | 31.689 | 6.795 |
| c2h2_distorted_start | linear | 273.15 | 24.895 | 19.463 | -5.432 | 23.322 | -1.574 (reference 24.896) | 30.272 | 5.377 |
| co2_rounded_6_decimals | linear | 273.15 | -17.198 | -17.198 | -0.000 | -17.198 | -0.000 | -17.198 | -0.000 |
| co2_rounded_3_decimals | linear | 273.15 | -17.193 | -17.193 | -0.000 | -17.193 | -0.000 | -17.193 | -0.000 |
| co2_distorted_start | linear | 273.15 | -17.198 | -20.872 | -3.674 | -17.198 | -0.000 | -4.102 | 13.096 |
| c8h2 | linear | 273.15 | 73.481 | 73.481 | -0.000 | 73.481 | -0.000 | not run | - |
| c8h2_distorted_start | linear | 273.15 | 73.481 | 74.559 | 1.077 | 71.900 | -1.574 (reference 73.474) | not run | - |
| c16h2 | linear | 273.15 | 138.404 | 138.404 | -0.000 | 138.404 | -0.000 | not run | - |
| c16h2_distorted_start | linear | 273.15 | 138.405 | 141.174 | 2.769 | 136.366 | -1.574 (reference 137.940) | not run | - |

## Heat capacity [J/(mol K)]

| case | rotor | T [K] | reference | current CP2K master | deviation | pull request | deviation | pull request without the test for nearly linear molecules | deviation |
|---|---|---|---|---|---|---|---|---|---|
| h2o | non-linear | 273.15 | 33.503 | 29.346 | -4.157 | 33.503 | 0.000 | not run | - |
| nh3 | non-linear | 273.15 | 34.526 | 30.369 | -4.157 | 34.526 | 0.000 | not run | - |
| ch4 | non-linear | 273.15 | 34.567 | 30.410 | -4.157 | 34.567 | 0.000 | not run | - |
| c2h4 | non-linear | 273.15 | 40.984 | 36.827 | -4.157 | 40.984 | 0.000 | not run | - |
| h2o2 | non-linear | 273.15 | 42.332 | 38.175 | -4.157 | 42.332 | 0.000 | not run | - |
| benzene | non-linear | 273.15 | 76.575 | 72.418 | -4.157 | 76.575 | 0.000 | not run | - |
| cyclopropane | non-linear | 273.15 | 49.385 | 45.228 | -4.157 | 49.385 | 0.000 | not run | - |
| methanol | non-linear | 273.15 | 43.645 | 39.488 | -4.157 | 43.645 | 0.000 | not run | - |
| formaldehyde | non-linear | 273.15 | 34.744 | 30.587 | -4.157 | 34.744 | 0.000 | not run | - |
| h2s | non-linear | 273.15 | 33.738 | 29.581 | -4.157 | 33.738 | 0.000 | not run | - |
| sf6 | non-linear | 273.15 | 105.427 | 101.270 | -4.157 | 105.427 | 0.000 | not run | - |
| hocl | non-linear | 273.15 | 36.363 | 32.206 | -4.157 | 36.363 | 0.000 | not run | - |
| ethane | non-linear | 273.15 | 47.976 | 43.819 | -4.157 | 47.976 | 0.000 | not run | - |
| allene | non-linear | 273.15 | 56.867 | 52.710 | -4.157 | 56.867 | 0.000 | not run | - |
| h2o_298K | non-linear | 298.15 | 33.646 | 29.489 | -4.157 | 33.647 | 0.000 | not run | - |
| h2o_1000K | non-linear | 1000.00 | 41.402 | 37.245 | -4.157 | 41.402 | 0.000 | not run | - |
| h2o_1bar | non-linear | 273.15 | 33.503 | 29.346 | -4.157 | 33.503 | 0.000 | not run | - |
| benzene_500K | non-linear | 500.00 | 140.326 | 136.169 | -4.157 | 140.326 | 0.000 | not run | - |
| co2_1000K | linear | 1000.00 | 53.382 | 53.382 | 0.000 | 53.382 | 0.000 | not run | - |
| h2o_distorted_start | non-linear | 273.15 | 33.502 | 29.345 | -4.157 | 33.502 | 0.000 | not run | - |
| nh3_distorted_start | non-linear | 273.15 | 34.516 | 30.358 | -4.157 | 34.516 | 0.000 | not run | - |
| benzene_distorted_start | non-linear | 273.15 | 76.571 | 72.414 | -4.157 | 76.571 | 0.000 | not run | - |
| ch3_radical | non-linear | 273.15 | 39.826 | 35.669 | -4.157 | 39.827 | 0.000 | not run | - |
| o2_triplet | linear | 273.15 | 29.169 | 29.169 | 0.000 | 29.169 | 0.000 | not run | - |
| nh3_planar_transition_state | non-linear | 273.15 | 33.677 | 31.531 | -2.146 | 33.677 | 0.000 | not run | - |
| h2 | linear | 273.15 | 29.101 | 29.101 | 0.000 | 29.101 | 0.000 | not run | - |
| n2 | linear | 273.15 | 29.105 | 29.105 | 0.000 | 29.105 | 0.000 | not run | - |
| co | linear | 273.15 | 29.109 | 29.109 | 0.000 | 29.109 | 0.000 | not run | - |
| co2 | linear | 273.15 | 36.509 | 36.509 | 0.000 | 36.509 | 0.000 | not run | - |
| hcn | linear | 273.15 | 34.016 | 34.016 | 0.000 | 34.016 | 0.000 | not run | - |
| c2h2 | linear | 273.15 | 41.899 | 41.899 | 0.000 | 41.899 | 0.000 | not run | - |
| n2o | linear | 273.15 | 38.190 | 38.190 | 0.000 | 38.190 | 0.000 | not run | - |
| hf | linear | 273.15 | 29.101 | 29.101 | 0.000 | 29.101 | 0.000 | not run | - |
| hcl | linear | 273.15 | 29.101 | 29.101 | 0.000 | 29.101 | 0.000 | not run | - |
| he_atom | atom | 273.15 | 20.786 | not printed | - | not printed | - | not run | - |
| ar_atom | atom | 273.15 | 20.786 | not printed | - | not printed | - | not run | - |
| h2o_fully_periodic | rotations kept | 273.15 | 42.540 | 50.854 | 8.315 | 42.540 | 0.000 | not run | - |
| hcn_rounded_6_decimals | linear | 273.15 | 34.016 | 31.562 | -2.454 | 34.016 | 0.000 | 35.720 | 1.703 |
| hcn_rounded_3_decimals | linear | 273.15 | 34.016 | 31.566 | -2.450 | 34.024 | 0.000 (reference 34.024) | 35.723 | 1.707 |
| hcn_distorted_start | linear | 273.15 | 34.016 | 31.564 | -2.452 | 34.020 | 0.000 (reference 34.020) | 35.722 | 1.705 |
| c2h2_rounded_6_decimals | linear | 273.15 | 41.899 | 37.536 | -4.363 | 41.899 | 0.000 | 41.693 | -0.205 |
| c2h2_rounded_3_decimals | linear | 273.15 | 41.899 | 37.488 | -4.411 | 41.825 | 0.000 (reference 41.825) | 41.645 | -0.254 |
| c2h2_distorted_start | linear | 273.15 | 41.899 | 38.351 | -3.548 | 41.894 | 0.000 (reference 41.894) | 42.508 | 0.609 |
| co2_rounded_6_decimals | linear | 273.15 | 36.509 | 36.509 | 0.000 | 36.509 | 0.000 | 36.509 | 0.000 |
| co2_rounded_3_decimals | linear | 273.15 | 36.516 | 36.516 | 0.000 | 36.516 | 0.000 | 36.516 | 0.000 |
| co2_distorted_start | linear | 273.15 | 36.509 | 32.924 | -3.585 | 36.508 | 0.000 (reference 36.508) | 37.081 | 0.573 |
| c8h2 | linear | 273.15 | 131.614 | 131.614 | 0.000 | 131.614 | 0.000 | not run | - |
| c8h2_distorted_start | linear | 273.15 | 131.614 | 123.373 | -8.241 | 131.618 | 0.000 (reference 131.618) | not run | - |
| c16h2 | linear | 273.15 | 252.369 | 252.369 | 0.000 | 252.369 | 0.000 | not run | - |
| c16h2_distorted_start | linear | 273.15 | 252.369 | 244.233 | -8.135 | 252.492 | 0.000 (reference 252.492) | not run | - |

## Rotational part and origin of the entropy deviation of the current CP2K master

Moments of inertia from make_table.py (optimised geometry, CP2K masses), in atomic units
(electron mass x bohr^2) as printed by CP2K under `ROT| Eigenvalues`, and their product in (kg m^2)^3,
the quantity that the current CP2K master compares with 1 to decide whether a molecule is non-linear.
'linear formula' = R (ln q + 1) with q from the largest moment of inertia only.
Deviation of the printed entropy = (a) linear formula used for a non-linear molecule
+ (b) printed symmetry number differs from the one of the point group + (c) rest (spin multiplicity,
NaN, -Infinity, and for the nearly linear cases the missing bending vibration).

| case | point group | sigma | sigma printed (master / pull request) | rotations removed by CP2K | moments of inertia [a.u.] | product [(kg m^2)^3] | q_rot reference | S_rot reference [J/(mol K)] | S_rot linear formula [J/(mol K)] | deviation of S, master [J/(mol K)] | (a) | (b) | (c) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| h2o | C2v | 2 | 2 / 2 | 3 | 3771.0, 7797.4, 11568.4 | 5.6e-141 | 37.193 | 42.538 | 27.465 | -15.073 | -15.073 | 0.000 | 0.000 |
| nh3 | C3v | 3 | 3 / 3 | 3 | 10784.4, 10784.4, 17644.3 | 3.4e-140 | 60.902 | 46.638 | 27.604 | -19.034 | -19.035 | 0.000 | 0.000 |
| ch4 | Td | 12 | 12 / 12 | 3 | 20638.7, 20638.7, 20638.7 | 1.5e-139 | 31.514 | 41.160 | 17.381 | -23.779 | -23.780 | 0.000 | 0.000 |
| c2h4 | D2h | 4 | 4 / 4 | 3 | 22013.7, 108192.1, 130205.8 | 5.1e-138 | 561.506 | 65.107 | 41.830 | -23.277 | -23.278 | 0.000 | 0.000 |
| h2o2 | C2 | 2 | 2 / 2 | 3 | 10708.5, 117316.5, 128025.1 | 2.7e-138 | 808.755 | 68.141 | 47.452 | -20.688 | -20.689 | 0.000 | 0.000 |
| benzene | D6h | 12 | 12 / 12 | 3 | 572496.4, 572496.4, 1144992.9 | 6.2e-135 | 6511.004 | 85.483 | 50.771 | -34.711 | -34.712 | 0.000 | 0.000 |
| cyclopropane | D3h | 6 | 6 / 6 | 3 | 161600.7, 161600.7, 258087.2 | 1.1e-136 | 1745.140 | 74.536 | 44.147 | -30.388 | -30.389 | 0.000 | 0.000 |
| methanol | Cs | 1 | 1 / 1 | 3 | 25752.1, 131388.4, 136191.8 | 7.6e-138 | 2737.885 | 78.280 | 53.730 | -24.550 | -24.550 | 0.000 | 0.000 |
| formaldehyde | C2v | 2 | 2 / 2 | 3 | 11222.9, 83777.7, 95000.6 | 1.5e-138 | 602.706 | 65.696 | 44.972 | -20.724 | -20.724 | 0.000 | 0.000 |
| h2s | C2v | 2 | 2 / 2 | 3 | 10178.4, 12079.9, 22258.3 | 4.5e-140 | 105.497 | 51.206 | 32.906 | -18.300 | -18.300 | 0.000 | 0.000 |
| sf6 | Oh | 24 | 24 / 24 | 3 | 1274612.2, 1274612.2, 1274612.2 | 3.4e-134 | 7647.349 | 86.821 | 45.900 | -40.920 | -40.921 | 0.000 | 0.000 |
| hocl | Cs | 1 | 1 / 1 | 3 | 5102.9, 219657.0, 224759.9 | 4.2e-138 | 2024.391 | 75.770 | 57.895 | -17.875 | -17.875 | 0.000 | 0.000 |
| ethane | D3d | 6 | 6 / 6 | 3 | 41126.9, 162889.1, 162889.1 | 1.8e-137 | 702.196 | 66.966 | 40.321 | -26.646 | -26.646 | 0.000 | 0.000 |
| allene | D2d | 4 | 4 / 4 | 3 | 22040.0, 366443.9, 366443.9 | 4.9e-137 | 1734.634 | 74.486 | 50.433 | -24.052 | -24.053 | 0.000 | 0.000 |
| h2o_298K | C2v | 2 | 2 / 2 | 3 | 3771.0, 7797.4, 11568.4 | 5.6e-141 | 42.414 | 43.630 | 28.193 | -15.437 | -15.437 | 0.000 | 0.000 |
| h2o_1000K | C2v | 2 | 2 / 2 | 3 | 3771.0, 7797.4, 11568.4 | 5.6e-141 | 260.532 | 58.723 | 38.255 | -20.468 | -20.468 | 0.000 | 0.000 |
| h2o_1bar | C2v | 2 | 2 / 2 | 3 | 3771.0, 7797.4, 11568.4 | 5.6e-141 | 37.193 | 42.538 | 27.465 | -15.073 | -15.073 | 0.000 | 0.000 |
| benzene_500K | D6h | 12 | 12 / 12 | 3 | 572496.4, 572496.4, 1144992.9 | 6.2e-135 | 16125.055 | 93.023 | 55.798 | -37.225 | -37.225 | 0.000 | 0.001 |
| co2_1000K | Dinfh | 2 | 2 / 2 | 2 | -0.0, 270922.6, 270922.6 | -5.4e-154 | 857.961 | 64.475 | - | 0.000 | 0.000 | 0.000 | 0.000 |
| h2o_distorted_start | C2v | 2 | 1 / 1 | 3 | 3773.2, 7797.4, 11570.6 | 5.7e-141 | 37.208 | 42.541 | 27.466 | -9.311 | -15.075 | 5.763 | 0.000 |
| nh3_distorted_start | C3v | 3 | 1 / 1 | 3 | 10789.9, 10792.5, 17642.2 | 3.4e-140 | 60.937 | 46.643 | 27.603 | -9.906 | -19.040 | 9.134 | 0.000 |
| benzene_distorted_start | D6h | 12 | 1 / 1 | 3 | 572477.6, 572538.3, 1145013.3 | 6.2e-135 | 6511.194 | 85.483 | 50.771 | -14.051 | -34.712 | 20.661 | 0.000 |
| ch3_radical | D3h | 6 | 6 / 6 | 3 | 11354.4, 11354.4, 22708.8 | 4.9e-140 | 36.372 | 42.352 | 23.938 | -24.177 | -18.414 | 0.000 | -5.763 |
| o2_triplet | Dinfh | 2 | 2 / 2 | 2 | -0.0, 75896.8, 75896.8 | -1.8e-156 | 65.652 | 43.105 | - | -9.134 | 0.000 | 0.000 | -9.134 |
| nh3_planar_transition_state | D3h | 6 | 6 / 6 | 3 | 9725.1, 9725.1, 19450.2 | 3.1e-140 | 28.831 | 40.420 | 22.651 | NaN | -17.770 | 0.000 | NaN |
| h2 | Dinfh | 2 | 2 / 2 | 2 | 0.0, 1922.8, 1922.8 | 0.0e+00 | 1.663 | 12.544 | - | 0.000 | 0.000 | 0.000 | 0.000 |
| n2 | Dinfh | 2 | 2 / 2 | 2 | -0.0, 55016.7, 55016.7 | -4.5e-156 | 47.590 | 40.430 | - | 0.000 | 0.000 | 0.000 | 0.000 |
| co | Cinfv | 1 | 1 / 1 | 2 | -0.0, 56470.5, 56470.5 | -2.4e-156 | 97.696 | 46.410 | - | 0.000 | 0.000 | 0.000 | 0.000 |
| co2 | Dinfh | 2 | 2 / 2 | 2 | -0.0, 270922.6, 270922.6 | -2.0e-152 | 234.352 | 53.685 | - | 0.000 | 0.000 | 0.000 | 0.000 |
| hcn | Cinfv | 1 | 1 / 1 | 2 | 0.0, 72906.9, 72906.9 | 1.8e-154 | 126.131 | 48.534 | - | 0.000 | 0.000 | 0.000 | 0.000 |
| c2h2 | Dinfh | 2 | 2 / 2 | 2 | -0.0, 91934.0, 91934.0 | -7.2e-159 | 79.524 | 44.699 | - | 0.000 | 0.000 | 0.000 | 0.000 |
| n2o | Cinfv | 1 | 1 / 1 | 2 | -0.0, 249423.5, 249423.5 | -1.8e-155 | 431.510 | 58.761 | - | 0.000 | 0.000 | 0.000 | 0.000 |
| hf | Cinfv | 1 | 1 / 1 | 2 | 0.0, 5353.3, 5353.3 | 0.0e+00 | 9.261 | 26.821 | - | 0.000 | 0.000 | 0.000 | 0.000 |
| hcl | Cinfv | 1 | 1 / 1 | 2 | 0.0, 10210.5, 10210.5 | 3.1e-156 | 17.665 | 32.190 | - | 0.000 | 0.000 | 0.000 | 0.000 |
| he_atom | - | 1 | not printed / not printed | 0 | 0.0, 0.0, 0.0 | 0.0e+00 | 1.000 | 0.000 | - | - | - | - | - |
| ar_atom | - | 1 | not printed / not printed | 0 | 0.0, 0.0, 0.0 | 0.0e+00 | 1.000 | 0.000 | - | - | - | - | - |
| h2o_fully_periodic | - | 1 | 2 / 2 | 0 | 3994.0, 7644.3, 11638.3 | 5.9e-141 | 1.000 | 0.000 | - | -Infinity | 0.000 | 0.000 | -Infinity |
| hcn_rounded_6_decimals | Cinfv | 1 | 1 / 1 | 3 | 0.0, 72906.9, 72906.9 | 5.0e-151 | 126.131 | 48.534 | - | -0.740 | 0.000 | 0.000 | -0.740 |
| hcn_rounded_3_decimals | Cinfv | 1 | 1 / 1 | 3 | 0.0, 72854.5, 72854.5 | 7.9e-146 | 126.040 | 48.528 | - | -0.738 | 0.000 | 0.000 | -0.738 |
| hcn_distorted_start | Cinfv | 1 | 1 / 1 | 3 | 0.0, 72904.7, 72904.7 | 9.1e-146 | 126.127 | 48.534 | - | -0.739 | 0.000 | 0.000 | -0.739 |
| c2h2_rounded_6_decimals | Dinfh | 2 | 2 / 2 | 3 | 0.0, 91934.0, 91934.0 | 1.0e-150 | 79.524 | 44.699 | - | -1.918 | 0.000 | 0.000 | -1.918 |
| c2h2_rounded_3_decimals | Dinfh | 2 | 2 / 2 | 3 | 0.0, 91957.3, 91957.3 | 4.1e-144 | 79.544 | 44.701 | - | -1.948 | 0.000 | 0.000 | -1.948 |
| c2h2_distorted_start | Dinfh | 2 | 1 / 1 | 3 | 0.0, 91933.1, 91933.1 | 1.9e-144 | 79.523 | 44.699 | - | 4.214 | 0.000 | 5.763 | -1.549 |
| co2_rounded_6_decimals | Dinfh | 2 | 2 / 2 | 2 | 0.0, 270922.8, 270922.8 | 5.3e-153 | 234.352 | 53.685 | - | 0.000 | 0.000 | 0.000 | 0.000 |
| co2_rounded_3_decimals | Dinfh | 2 | 2 / 2 | 2 | -0.0, 270864.3, 270864.3 | -9.4e-153 | 234.302 | 53.683 | - | 0.000 | 0.000 | 0.000 | 0.000 |
| co2_distorted_start | Dinfh | 2 | 2 / 2 | 3 | 0.0, 270924.6, 270924.6 | 8.6e-146 | 234.354 | 53.685 | - | -1.353 | 0.000 | 0.000 | -1.353 |
| c8h2 | Dinfh | 2 | 2 / 2 | 2 | -0.0, 5806261.3, 5806261.3 | -1.4e-154 | 5022.501 | 79.168 | - | 0.001 | 0.000 | 0.000 | 0.001 |
| c8h2_distorted_start | Dinfh | 2 | 1 / 1 | 3 | 68.6, 5805790.4, 5805858.6 | 3.8e-137 | 5022.152 | 79.167 | - | -12.329 | 0.000 | 5.763 | -18.092 |
| c16h2 | Dinfh | 2 | 2 / 2 | 2 | -0.0, 45308204.0, 45308204.0 | -1.8e-151 | 39192.257 | 96.250 | - | 0.001 | 0.000 | 0.000 | 0.001 |
| c16h2_distorted_start | Dinfh | 2 | 1 / 1 | 3 | 242.9, 45296215.2, 45296330.3 | 8.3e-135 | 39181.986 | 96.248 | - | -18.435 | 0.000 | 5.763 | -24.198 |

## Printed symmetry number for other values of EPS_SYMMETRY (pull request)

Default of CP2K: EPS_SYMMETRY 1.0E-4. Added after the first results, see README.md.

| case | point group | sigma | default 1.0E-4 | 1.0E-3 | 1.0E-2 | 1.0E-1 |
|---|---|---|---|---|---|---|
| h2o | C2v | 2 | 2 | 2 | 2 | 2 |
| nh3 | C3v | 3 | 3 | 3 | 3 | 3 |
| ch4 | Td | 12 | 12 | 12 | 12 | 12 |
| c2h4 | D2h | 4 | 4 | 4 | 4 | 4 |
| h2o2 | C2 | 2 | 2 | 2 | 2 | 2 |
| benzene | D6h | 12 | 12 | 12 | 12 | 12 |
| cyclopropane | D3h | 6 | 6 | 6 | 6 | 6 |
| methanol | Cs | 1 | 1 | 1 | 1 | 1 |
| formaldehyde | C2v | 2 | 2 | 2 | 2 | 2 |
| h2s | C2v | 2 | 2 | 2 | 2 | 2 |
| sf6 | Oh | 24 | 24 | 24 | 24 | 24 |
| hocl | Cs | 1 | 1 | 1 | 1 | 1 |
| ethane | D3d | 6 | 6 | 6 | 6 | 6 |
| allene | D2d | 4 | 4 | 4 | 4 | 4 |
| h2o_298K | C2v | 2 | 2 | 2 | 2 | 2 |
| h2o_1000K | C2v | 2 | 2 | 2 | 2 | 2 |
| h2o_1bar | C2v | 2 | 2 | 2 | 2 | 2 |
| benzene_500K | D6h | 12 | 12 | 12 | 12 | 12 |
| co2_1000K | Dinfh | 2 | 2 | 2 | 2 | 2 |
| h2o_distorted_start | C2v | 2 | 1 | 2 | 2 | 2 |
| nh3_distorted_start | C3v | 3 | 1 | 3 | 3 | 3 |
| benzene_distorted_start | D6h | 12 | 1 | 1 | 4 | 12 |
| ch3_radical | D3h | 6 | 6 | 6 | 6 | 6 |
| o2_triplet | Dinfh | 2 | 2 | 2 | 2 | 2 |
| nh3_planar_transition_state | D3h | 6 | 6 | 6 | 6 | 6 |
| h2 | Dinfh | 2 | 2 | 2 | 2 | 2 |
| n2 | Dinfh | 2 | 2 | 2 | 2 | 2 |
| co | Cinfv | 1 | 1 | 1 | 1 | 1 |
| co2 | Dinfh | 2 | 2 | 2 | 2 | 2 |
| hcn | Cinfv | 1 | 1 | 1 | 1 | 1 |
| c2h2 | Dinfh | 2 | 2 | 2 | 2 | 2 |
| n2o | Cinfv | 1 | 1 | 1 | 1 | 1 |
| hf | Cinfv | 1 | 1 | 1 | 1 | 1 |
| hcl | Cinfv | 1 | 1 | 1 | 1 | 1 |
| h2o_fully_periodic | - | 1 | 2 | 2 | 2 | 2 |
| hcn_rounded_6_decimals | Cinfv | 1 | 1 | 1 | 1 | 1 |
| hcn_rounded_3_decimals | Cinfv | 1 | 1 | 1 | 1 | 1 |
| hcn_distorted_start | Cinfv | 1 | 1 | 1 | 1 | 1 |
| c2h2_rounded_6_decimals | Dinfh | 2 | 2 | 2 | 2 | 2 |
| c2h2_rounded_3_decimals | Dinfh | 2 | 2 | 20 | 2 | 2 |
| c2h2_distorted_start | Dinfh | 2 | 1 | 1 | 2 | 2 |
| co2_rounded_6_decimals | Dinfh | 2 | 2 | 2 | 2 | 2 |
| co2_rounded_3_decimals | Dinfh | 2 | 2 | 2 | 2 | 2 |
| co2_distorted_start | Dinfh | 2 | 2 | 2 | 2 | 2 |
| c8h2 | Dinfh | 2 | 2 | 2 | 2 | 2 |
| c8h2_distorted_start | Dinfh | 2 | 1 | 1 | 20 | 40 |
| c16h2 | Dinfh | 2 | 2 | 2 | 2 | 2 |
| c16h2_distorted_start | Dinfh | 2 | 1 | 1 | 1 | 40 |

## Imaginary frequencies

| case | run | number of frequencies | of these not positive | lowest [1/cm] |
|---|---|---|---|---|
| h2o | current CP2K master | 3 | 0 | 1438.09 |
| h2o | pull request | 3 | 0 | 1438.09 |
| nh3 | current CP2K master | 6 | 0 | 1048.53 |
| nh3 | pull request | 6 | 0 | 1048.53 |
| ch4 | current CP2K master | 9 | 0 | 1365.45 |
| ch4 | pull request | 9 | 0 | 1365.45 |
| c2h4 | current CP2K master | 12 | 0 | 809.65 |
| c2h4 | pull request | 12 | 0 | 809.65 |
| h2o2 | current CP2K master | 6 | 0 | 208.98 |
| h2o2 | pull request | 6 | 0 | 208.98 |
| benzene | current CP2K master | 30 | 0 | 365.12 |
| benzene | pull request | 30 | 0 | 365.12 |
| cyclopropane | current CP2K master | 21 | 0 | 765.63 |
| cyclopropane | pull request | 21 | 0 | 765.63 |
| methanol | current CP2K master | 12 | 0 | 293.52 |
| methanol | pull request | 12 | 0 | 293.52 |
| formaldehyde | current CP2K master | 6 | 0 | 1123.22 |
| formaldehyde | pull request | 6 | 0 | 1123.22 |
| h2s | current CP2K master | 3 | 0 | 1262.04 |
| h2s | pull request | 3 | 0 | 1262.04 |
| sf6 | current CP2K master | 15 | 0 | 273.83 |
| sf6 | pull request | 15 | 0 | 273.83 |
| hocl | current CP2K master | 3 | 0 | 812.29 |
| hocl | pull request | 3 | 0 | 812.29 |
| ethane | current CP2K master | 18 | 0 | 259.20 |
| ethane | pull request | 18 | 0 | 259.20 |
| allene | current CP2K master | 15 | 0 | 317.28 |
| allene | pull request | 15 | 0 | 317.28 |
| h2o_298K | current CP2K master | 3 | 0 | 1438.09 |
| h2o_298K | pull request | 3 | 0 | 1438.09 |
| h2o_1000K | current CP2K master | 3 | 0 | 1438.09 |
| h2o_1000K | pull request | 3 | 0 | 1438.09 |
| h2o_1bar | current CP2K master | 3 | 0 | 1438.09 |
| h2o_1bar | pull request | 3 | 0 | 1438.09 |
| benzene_500K | current CP2K master | 30 | 0 | 365.12 |
| benzene_500K | pull request | 30 | 0 | 365.12 |
| co2_1000K | current CP2K master | 4 | 0 | 628.27 |
| co2_1000K | pull request | 4 | 0 | 628.27 |
| h2o_distorted_start | current CP2K master | 3 | 0 | 1438.65 |
| h2o_distorted_start | pull request | 3 | 0 | 1438.65 |
| nh3_distorted_start | current CP2K master | 6 | 0 | 1051.39 |
| nh3_distorted_start | pull request | 6 | 0 | 1051.39 |
| benzene_distorted_start | current CP2K master | 30 | 0 | 365.07 |
| benzene_distorted_start | pull request | 30 | 0 | 365.07 |
| ch3_radical | current CP2K master | 6 | 0 | 399.51 |
| ch3_radical | pull request | 6 | 0 | 399.51 |
| o2_triplet | current CP2K master | 1 | 0 | 1755.85 |
| o2_triplet | pull request | 1 | 0 | 1755.85 |
| nh3_planar_transition_state | current CP2K master | 6 | 1 | -837.70 |
| nh3_planar_transition_state | pull request | 6 | 1 | -837.70 |
| h2 | current CP2K master | 1 | 0 | 5002.61 |
| h2 | pull request | 1 | 0 | 5002.61 |
| n2 | current CP2K master | 1 | 0 | 2377.45 |
| n2 | pull request | 1 | 0 | 2377.45 |
| co | current CP2K master | 1 | 0 | 2240.94 |
| co | pull request | 1 | 0 | 2240.94 |
| co2 | current CP2K master | 4 | 0 | 628.27 |
| co2 | pull request | 4 | 0 | 628.27 |
| hcn | current CP2K master | 4 | 0 | 769.89 |
| hcn | pull request | 4 | 0 | 769.89 |
| c2h2 | current CP2K master | 7 | 0 | 544.99 |
| c2h2 | pull request | 7 | 0 | 544.99 |
| n2o | current CP2K master | 4 | 0 | 540.99 |
| n2o | pull request | 4 | 0 | 540.99 |
| hf | current CP2K master | 1 | 0 | 3836.65 |
| hf | pull request | 1 | 0 | 3836.65 |
| hcl | current CP2K master | 1 | 0 | 2840.54 |
| hcl | pull request | 1 | 0 | 2840.54 |
| h2o_fully_periodic | current CP2K master | 6 | 0 | 186.59 |
| h2o_fully_periodic | pull request | 6 | 0 | 186.59 |
| hcn_rounded_6_decimals | current CP2K master | 3 | 0 | 769.90 |
| hcn_rounded_6_decimals | pull request | 4 | 0 | 769.90 |
| hcn_rounded_6_decimals | pull request without the test for nearly linear molecules | 3 | 0 | 769.90 |
| hcn_rounded_3_decimals | current CP2K master | 3 | 0 | 769.36 |
| hcn_rounded_3_decimals | pull request | 4 | 0 | 769.36 |
| hcn_rounded_3_decimals | pull request without the test for nearly linear molecules | 3 | 0 | 769.36 |
| hcn_distorted_start | current CP2K master | 3 | 0 | 769.60 |
| hcn_distorted_start | pull request | 4 | 0 | 769.60 |
| hcn_distorted_start | pull request without the test for nearly linear molecules | 3 | 0 | 769.60 |
| c2h2_rounded_6_decimals | current CP2K master | 6 | 0 | 545.00 |
| c2h2_rounded_6_decimals | pull request | 7 | 0 | 544.99 |
| c2h2_rounded_6_decimals | pull request without the test for nearly linear molecules | 6 | 0 | 545.00 |
| c2h2_rounded_3_decimals | current CP2K master | 6 | 0 | 547.63 |
| c2h2_rounded_3_decimals | pull request | 7 | 0 | 547.63 |
| c2h2_rounded_3_decimals | pull request without the test for nearly linear molecules | 6 | 0 | 547.63 |
| c2h2_distorted_start | current CP2K master | 6 | 0 | 545.14 |
| c2h2_distorted_start | pull request | 7 | 0 | 545.14 |
| c2h2_distorted_start | pull request without the test for nearly linear molecules | 6 | 0 | 545.14 |
| co2_rounded_6_decimals | current CP2K master | 4 | 0 | 628.27 |
| co2_rounded_6_decimals | pull request | 4 | 0 | 628.27 |
| co2_rounded_6_decimals | pull request without the test for nearly linear molecules | 4 | 0 | 628.27 |
| co2_rounded_3_decimals | current CP2K master | 4 | 0 | 627.82 |
| co2_rounded_3_decimals | pull request | 4 | 0 | 627.82 |
| co2_rounded_3_decimals | pull request without the test for nearly linear molecules | 4 | 0 | 627.82 |
| co2_distorted_start | current CP2K master | 3 | 0 | 628.28 |
| co2_distorted_start | pull request | 4 | 0 | 628.28 |
| co2_distorted_start | pull request without the test for nearly linear molecules | 3 | 0 | 628.28 |
| c8h2 | current CP2K master | 25 | 0 | 58.59 |
| c8h2 | pull request | 25 | 0 | 58.59 |
| c8h2_distorted_start | current CP2K master | 24 | 0 | 58.52 |
| c8h2_distorted_start | pull request | 25 | 0 | 58.52 |
| c16h2 | current CP2K master | 49 | 0 | 14.97 |
| c16h2 | pull request | 49 | 0 | 14.97 |
| c16h2_distorted_start | current CP2K master | 48 | 0 | 14.09 |
| c16h2_distorted_start | pull request | 49 | 0 | 13.98 |
