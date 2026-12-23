# Printed frequencies: current CP2K master and pull request

Written by make_table_printed_frequencies.py. Compared as printed (all digits): the lines `VIB|Frequency`,
`VIB|Intensities`, `VIB|Red.Masses` and `VIB|Frc consts` of `vib_current_master.out` and `vib_pull_request.out`.

| case | frequencies, current CP2K master | frequencies, pull request | all printed lines identical |
|---|---|---|---|
| allene | 15 | 15 | yes |
| ar_atom | 0 | 0 | yes |
| benzene | 30 | 30 | yes |
| benzene_500K | 30 | 30 | yes |
| benzene_distorted_start | 30 | 30 | yes |
| c16h2 | 49 | 49 | yes |
| c16h2_distorted_start | 48 | 49 | no |
| c2h2 | 7 | 7 | yes |
| c2h2_distorted_start | 6 | 7 | no |
| c2h2_rounded_3_decimals | 6 | 7 | no |
| c2h2_rounded_6_decimals | 6 | 7 | no |
| c2h4 | 12 | 12 | yes |
| c8h2 | 25 | 25 | yes |
| c8h2_distorted_start | 24 | 25 | no |
| ch3_radical | 6 | 6 | yes |
| ch4 | 9 | 9 | yes |
| co | 1 | 1 | yes |
| co2 | 4 | 4 | yes |
| co2_1000K | 4 | 4 | yes |
| co2_distorted_start | 3 | 4 | no |
| co2_rounded_3_decimals | 4 | 4 | yes |
| co2_rounded_6_decimals | 4 | 4 | yes |
| cyclopropane | 21 | 21 | yes |
| ethane | 18 | 18 | yes |
| formaldehyde | 6 | 6 | yes |
| h2 | 1 | 1 | yes |
| h2o | 3 | 3 | yes |
| h2o2 | 6 | 6 | yes |
| h2o_1000K | 3 | 3 | yes |
| h2o_1bar | 3 | 3 | yes |
| h2o_298K | 3 | 3 | yes |
| h2o_distorted_start | 3 | 3 | yes |
| h2o_fully_periodic | 6 | 6 | yes |
| h2s | 3 | 3 | yes |
| hcl | 1 | 1 | yes |
| hcn | 4 | 4 | yes |
| hcn_distorted_start | 3 | 4 | no |
| hcn_rounded_3_decimals | 3 | 4 | no |
| hcn_rounded_6_decimals | 3 | 4 | no |
| he_atom | 0 | 0 | yes |
| hf | 1 | 1 | yes |
| hocl | 3 | 3 | yes |
| methanol | 12 | 12 | yes |
| n2 | 1 | 1 | yes |
| n2o | 4 | 4 | yes |
| nh3 | 6 | 6 | yes |
| nh3_distorted_start | 6 | 6 | yes |
| nh3_planar_transition_state | 6 | 6 | yes |
| o2_triplet | 1 | 1 | yes |
| sf6 | 15 | 15 | yes |

Identical in 41 of 50 cases. Different: c16h2_distorted_start, c2h2_distorted_start, c2h2_rounded_3_decimals, c2h2_rounded_6_decimals, c8h2_distorted_start, co2_distorted_start, hcn_distorted_start, hcn_rounded_3_decimals, hcn_rounded_6_decimals.
