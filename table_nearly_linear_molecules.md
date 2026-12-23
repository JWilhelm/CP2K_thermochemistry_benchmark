# Linear molecules with slightly wrong coordinates and thin non-linear molecules

Written by make_table_nearly_linear_molecules.py. a.u. = electron mass x bohr², the unit of `ROT| Eigenvalues`
in the CP2K output. The axis is the principal axis of the smallest moment of inertia.

## 1. Linear molecules, every atom displaced at random

Largest value of 200 random draws; each Cartesian coordinate of each atom is displaced
by a random number between minus and plus the given displacement.

| molecule | atoms | length [Å] | displacement [Å] | smallest moment [u Å²] | smallest moment [a.u.] | smallest / largest | largest distance of an atom from the axis [Å] |
|---|---|---|---|---|---|---|---|
| HCN | 3 | 2.2 | 0.001 | 1.19e-05 | 7.77e-02 | 1.0e-06 | 0.0029 |
| HCN | 3 | 2.2 | 0.01 | 1.21e-03 | 7.85e+00 | 1.1e-04 | 0.0294 |
| HCN | 3 | 2.2 | 0.05 | 3.16e-02 | 2.06e+02 | 3.0e-03 | 0.1493 |
| C2H2 | 4 | 3.3 | 0.001 | 1.49e-05 | 9.67e-02 | 1.0e-06 | 0.0027 |
| C2H2 | 4 | 3.3 | 0.01 | 1.48e-03 | 9.67e+00 | 1.0e-04 | 0.0273 |
| C2H2 | 4 | 3.3 | 0.05 | 3.70e-02 | 2.41e+02 | 2.6e-03 | 0.1365 |
| CO2 | 3 | 2.3 | 0.001 | 3.84e-05 | 2.50e-01 | 8.9e-07 | 0.0015 |
| CO2 | 3 | 2.3 | 0.01 | 3.84e-03 | 2.50e+01 | 9.0e-05 | 0.0153 |
| CO2 | 3 | 2.3 | 0.05 | 9.64e-02 | 6.27e+02 | 2.3e-03 | 0.0764 |
| OCS | 3 | 2.7 | 0.001 | 3.95e-05 | 2.57e-01 | 4.8e-07 | 0.0016 |
| OCS | 3 | 2.7 | 0.01 | 3.96e-03 | 2.58e+01 | 4.8e-05 | 0.0158 |
| OCS | 3 | 2.7 | 0.05 | 9.98e-02 | 6.50e+02 | 1.2e-03 | 0.0798 |
| IC2I (I-C≡C-I) | 4 | 5.2 | 0.001 | 8.24e-05 | 5.36e-01 | 4.8e-08 | 0.0022 |
| IC2I (I-C≡C-I) | 4 | 5.2 | 0.01 | 8.24e-03 | 5.36e+01 | 4.8e-06 | 0.0224 |
| IC2I (I-C≡C-I) | 4 | 5.2 | 0.05 | 2.06e-01 | 1.34e+03 | 1.2e-04 | 0.1120 |
| C8H2 (polyyne) | 10 | 11.1 | 0.001 | 9.27e-05 | 6.04e-01 | 1.0e-07 | 0.0021 |
| C8H2 (polyyne) | 10 | 11.1 | 0.01 | 9.28e-03 | 6.04e+01 | 1.0e-05 | 0.0210 |
| C8H2 (polyyne) | 10 | 11.1 | 0.05 | 2.32e-01 | 1.51e+03 | 2.6e-04 | 0.1048 |
| C40H2 (polyyne) | 42 | 52.4 | 0.001 | 4.13e-04 | 2.69e+00 | 3.8e-09 | 0.0016 |
| C40H2 (polyyne) | 42 | 52.4 | 0.01 | 4.13e-02 | 2.69e+02 | 3.8e-07 | 0.0165 |
| C40H2 (polyyne) | 42 | 52.4 | 0.05 | 1.03e+00 | 6.73e+03 | 9.6e-06 | 0.0824 |
| C80H2 (polyyne) | 82 | 103.9 | 0.001 | 7.41e-04 | 4.82e+00 | 8.6e-10 | 0.0017 |
| C80H2 (polyyne) | 82 | 103.9 | 0.01 | 7.41e-02 | 4.82e+02 | 8.6e-08 | 0.0166 |
| C80H2 (polyyne) | 82 | 103.9 | 0.05 | 1.85e+00 | 1.21e+04 | 2.2e-06 | 0.0827 |

## 2. Thin non-linear molecules (built from standard bond lengths and angles)

| molecule | atoms | length [Å] | smallest moment [u Å²] | smallest moment [a.u.] | largest moment [u Å²] | smallest / largest | largest distance of an atom from the axis [Å] |
|---|---|---|---|---|---|---|---|
| HN3 | 4 | 2.9 | 8.35e-01 | 5.43e+03 | 4.28e+01 | 2.0e-02 | 0.8306 |
| HNCO | 4 | 3.1 | 5.84e-01 | 3.80e+03 | 4.62e+01 | 1.3e-02 | 0.6908 |
| H2C3 (H2C=C=C:) | 5 | 3.3 | 1.76e+00 | 1.15e+04 | 4.90e+01 | 3.6e-02 | 0.9343 |
| H2C6 | 8 | 7.1 | 1.76e+00 | 1.15e+04 | 3.85e+02 | 4.6e-03 | 0.9343 |
| H2C20 | 22 | 25.3 | 1.76e+00 | 1.15e+04 | 1.38e+04 | 1.3e-04 | 0.9343 |
| H2C40 | 42 | 51.3 | 1.76e+00 | 1.15e+04 | 1.10e+05 | 1.6e-05 | 0.9343 |
| H2C80 | 82 | 103.3 | 1.76e+00 | 1.15e+04 | 8.71e+05 | 2.0e-06 | 0.9343 |
| H3C-(C≡C)20-CH3 | 48 | 53.9 | 6.30e+00 | 4.10e+04 | 1.28e+05 | 4.9e-05 | 1.0210 |
| n-C20H42 | 62 | 25.2 | 1.22e+02 | 7.96e+05 | 1.54e+04 | 7.9e-03 | 1.4642 |
| n-C40H82 | 122 | 50.6 | 2.45e+02 | 1.60e+06 | 1.22e+05 | 2.0e-03 | 1.4951 |
| n-C80H162 | 242 | 101.3 | 4.91e+02 | 3.19e+06 | 9.68e+05 | 5.1e-04 | 1.5112 |
| polyoxymethylene helix, 52 units | 210 | 100.7 | 9.15e+02 | 5.95e+06 | 1.33e+06 | 6.9e-04 | 1.6987 |
| CO2 bent to 175 degrees | 3 | 2.3 | 2.24e-02 | 1.46e+02 | 4.30e+01 | 5.2e-04 | 0.0368 |
| CO2 bent to 170 degrees | 3 | 2.3 | 8.93e-02 | 5.81e+02 | 4.28e+01 | 2.1e-03 | 0.0735 |
| CO2 bent to 160 degrees | 3 | 2.3 | 3.54e-01 | 2.31e+03 | 4.21e+01 | 8.4e-03 | 0.1465 |

## 3. Geometries of the test set

| molecule | atoms | length [Å] | smallest moment [u Å²] | smallest moment [a.u.] | largest moment [u Å²] | smallest / largest | largest distance of an atom from the axis [Å] |
|---|---|---|---|---|---|---|---|
| h2o (non-linear) | 3 | 1.5 | 5.79e-01 | 3.77e+03 | 1.78e+00 | 3.3e-01 | 0.5052 |
| nh3 (non-linear) | 4 | 1.6 | 1.66e+00 | 1.08e+04 | 2.71e+00 | 6.1e-01 | 0.9891 |
| ch4 (non-linear) | 5 | 1.8 | 3.17e+00 | 2.06e+04 | 3.17e+00 | 1.0e+00 | 1.0758 |
| c2h4 (non-linear) | 6 | 3.1 | 3.38e+00 | 2.20e+04 | 2.00e+01 | 1.7e-01 | 0.9158 |
| h2o2 (non-linear) | 4 | 2.6 | 1.65e+00 | 1.07e+04 | 1.97e+01 | 8.4e-02 | 0.8515 |
| benzene (non-linear) | 12 | 4.9 | 8.79e+01 | 5.72e+05 | 1.76e+02 | 5.0e-01 | 2.3833 |
| cyclopropane (non-linear) | 9 | 3.1 | 2.48e+01 | 1.62e+05 | 3.96e+01 | 6.3e-01 | 1.6765 |
| methanol (non-linear) | 6 | 2.8 | 3.96e+00 | 2.58e+04 | 2.09e+01 | 1.9e-01 | 1.0396 |
| formaldehyde (non-linear) | 4 | 2.0 | 1.72e+00 | 1.12e+04 | 1.46e+01 | 1.2e-01 | 0.9248 |
| h2s (non-linear) | 3 | 1.9 | 1.56e+00 | 1.02e+04 | 3.42e+00 | 4.6e-01 | 0.8543 |
| sf6 (non-linear) | 7 | 3.2 | 1.96e+02 | 1.27e+06 | 1.96e+02 | 1.0e+00 | 1.6050 |
| hocl (non-linear) | 3 | 2.2 | 7.84e-01 | 5.10e+03 | 3.45e+01 | 2.3e-02 | 0.8444 |
| ethane (non-linear) | 8 | 3.1 | 6.32e+00 | 4.11e+04 | 2.50e+01 | 2.5e-01 | 1.0221 |
| allene (non-linear) | 7 | 4.0 | 3.39e+00 | 2.20e+04 | 5.63e+01 | 6.0e-02 | 0.9164 |
| h2o_298K (non-linear) | 3 | 1.5 | 5.79e-01 | 3.77e+03 | 1.78e+00 | 3.3e-01 | 0.5052 |
| h2o_1000K (non-linear) | 3 | 1.5 | 5.79e-01 | 3.77e+03 | 1.78e+00 | 3.3e-01 | 0.5052 |
| h2o_1bar (non-linear) | 3 | 1.5 | 5.79e-01 | 3.77e+03 | 1.78e+00 | 3.3e-01 | 0.5052 |
| benzene_500K (non-linear) | 12 | 4.9 | 8.79e+01 | 5.72e+05 | 1.76e+02 | 5.0e-01 | 2.3833 |
| co2_1000K (linear) | 3 | 2.3 | 6.31e-15 | 4.11e-11 | 4.16e+01 | 1.5e-16 | 0.0000 |
| h2o_distorted_start (non-linear) | 3 | 1.5 | 5.80e-01 | 3.77e+03 | 1.78e+00 | 3.3e-01 | 0.5054 |
| nh3_distorted_start (non-linear) | 4 | 1.6 | 1.66e+00 | 1.08e+04 | 2.71e+00 | 6.1e-01 | 0.9517 |
| benzene_distorted_start (non-linear) | 12 | 4.9 | 8.79e+01 | 5.72e+05 | 1.76e+02 | 5.0e-01 | 2.4567 |
| ch3_radical (non-linear) | 4 | 1.9 | 1.74e+00 | 1.14e+04 | 3.49e+00 | 5.0e-01 | 0.9302 |
| o2_triplet (linear) | 2 | 1.2 | 0.00e+00 | 0.00e+00 | 1.17e+01 | 0.0e+00 | 0.0000 |
| nh3_planar_transition_state (non-linear) | 4 | 1.7 | 1.49e+00 | 9.73e+03 | 2.99e+00 | 5.0e-01 | 0.9940 |
| h2 (linear) | 2 | 0.8 | 0.00e+00 | 0.00e+00 | 2.95e-01 | 0.0e+00 | 0.0000 |
| n2 (linear) | 2 | 1.1 | 0.00e+00 | 0.00e+00 | 8.45e+00 | 0.0e+00 | 0.0000 |
| co (linear) | 2 | 1.1 | 0.00e+00 | 0.00e+00 | 8.67e+00 | 0.0e+00 | 0.0000 |
| co2 (linear) | 3 | 2.3 | 1.84e-16 | 1.20e-12 | 4.16e+01 | 4.4e-18 | 0.0000 |
| hcn (linear) | 3 | 2.2 | 0.00e+00 | 0.00e+00 | 1.12e+01 | 0.0e+00 | 0.0000 |
| c2h2 (linear) | 4 | 3.3 | 0.00e+00 | 0.00e+00 | 1.41e+01 | 0.0e+00 | 0.0000 |
| n2o (linear) | 3 | 2.3 | 3.42e-15 | 2.23e-11 | 3.83e+01 | 8.9e-17 | 0.0000 |
| hf (linear) | 2 | 0.9 | 0.00e+00 | 0.00e+00 | 8.22e-01 | 0.0e+00 | 0.0000 |
| hcl (linear) | 2 | 1.3 | 1.71e-16 | 1.11e-12 | 1.57e+00 | 1.1e-16 | 0.0000 |
| h2o_fully_periodic (rotations kept) | 3 | 1.5 | 6.14e-01 | 3.99e+03 | 1.79e+00 | 3.4e-01 | 0.5199 |
| hcn_rounded_6_decimals (linear) | 3 | 2.2 | 8.79e-13 | 5.72e-09 | 1.12e+01 | 7.8e-14 | 0.0000 |
| hcn_rounded_3_decimals (linear) | 3 | 2.2 | 1.39e-07 | 9.02e-04 | 1.12e+01 | 1.2e-08 | 0.0003 |
| hcn_distorted_start (linear) | 3 | 2.2 | 1.59e-07 | 1.04e-03 | 1.12e+01 | 1.4e-08 | 0.0003 |
| c2h2_rounded_6_decimals (linear) | 4 | 3.3 | 1.15e-12 | 7.49e-09 | 1.41e+01 | 8.1e-14 | 0.0000 |
| c2h2_rounded_3_decimals (linear) | 4 | 3.3 | 4.50e-06 | 2.93e-02 | 1.41e+01 | 3.2e-07 | 0.0012 |
| c2h2_distorted_start (linear) | 4 | 3.3 | 2.08e-06 | 1.35e-02 | 1.41e+01 | 1.5e-07 | 0.0012 |
| co2_rounded_6_decimals (linear) | 3 | 2.3 | 7.11e-15 | 4.63e-11 | 4.16e+01 | 1.7e-16 | 0.0000 |
| co2_rounded_3_decimals (linear) | 3 | 2.3 | 1.32e-17 | 8.58e-14 | 4.16e+01 | 3.2e-19 | 0.0000 |
| co2_distorted_start (linear) | 3 | 2.3 | 1.09e-08 | 7.10e-05 | 4.16e+01 | 2.6e-10 | 0.0000 |
| c8h2 (linear) | 10 | 11.0 | 0.00e+00 | 0.00e+00 | 8.92e+02 | 0.0e+00 | 0.0000 |
| c8h2_distorted_start (linear) | 10 | 11.0 | 1.05e-02 | 6.86e+01 | 8.92e+02 | 1.2e-05 | 0.0250 |
| c16h2 (linear) | 18 | 21.3 | 0.00e+00 | 0.00e+00 | 6.96e+03 | 0.0e+00 | 0.0000 |
| c16h2_distorted_start (linear) | 18 | 21.3 | 3.73e-02 | 2.43e+02 | 6.96e+03 | 5.4e-06 | 0.0296 |
