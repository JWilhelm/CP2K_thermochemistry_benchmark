# Short molecular dynamics runs (10 steps, GFN1-xTB)

Written by make_table_molecular_dynamics.py. Invariants = translations and rotations that CP2K takes out
of the number of degrees of freedom. 'identical' = time, kinetic energy, temperature, potential energy
and conserved quantity of all steps (file md-1.ener) are the same to all printed digits in both builds.

| case | atoms | cell | current CP2K master: invariants / degrees of freedom / T at step 0 and 10 [K] | pull request: invariants / degrees of freedom / T at step 0 and 10 [K] | identical |
|---|---|---|---|---|---|
| h2o_nvt | 3 | not periodic | 6 / 3 / 300.000, 230.482 | 6 / 3 / 300.000, 230.482 | yes |
| h2o_nve | 3 | not periodic | 6 / 3 / 300.000, 161.192 | 6 / 3 / 300.000, 161.192 | yes |
| benzene_nvt | 12 | not periodic | 6 / 30 / 300.000, 193.500 | 6 / 30 / 300.000, 193.500 | yes |
| h2o_and_co2_nvt | 6 | not periodic | 6 / 12 / 300.000, 320.803 | 6 / 12 / 300.000, 320.803 | yes |
| hcn_exactly_linear_nvt | 3 | not periodic | 5 / 4 / 300.000, 239.164 | 5 / 4 / 300.000, 239.164 | yes |
| hcn_rounded_3_decimals_nvt | 3 | not periodic | 6 / 3 / 300.000, 263.395 | 6 / 3 / 300.000, 263.395 | yes |
| hcn_rounded_3_decimals_nve | 3 | not periodic | 6 / 3 / 300.000, 212.379 | 6 / 3 / 300.000, 212.379 | yes |
| c2h2_rounded_6_decimals_nvt | 4 | not periodic | 6 / 6 / 300.000, 144.930 | 6 / 6 / 300.000, 144.930 | yes |
| h2o_periodic_nvt | 3 | periodic | 3 / 6 / 300.000, 219.294 | 3 / 6 / 300.000, 219.294 | yes |
| hcn_rounded_3_decimals_periodic_nvt | 3 | periodic | 3 / 6 / 300.000, 199.368 | 3 / 6 / 300.000, 199.368 | yes |
