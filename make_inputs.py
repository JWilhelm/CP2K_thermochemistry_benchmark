#!/usr/bin/env python3
"""Write the CP2K inputs of all test cases (geometry optimisation and vibrational analysis
with thermochemistry, GFN1-xTB) into cases/<name>/.

The list CASES below is the complete test set. It was fixed before the first run.
"""
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def ring(radius, n, z=0.0, phase_deg=0.0):
    angles = np.deg2rad(phase_deg + 360.0 * np.arange(n) / n)
    return [(radius * np.cos(a), radius * np.sin(a), z) for a in angles]


def rotated(atoms, axis=(1.0, 2.0, 3.0), angle_deg=40.0):
    """Rotate a molecule so that no bond lies along a Cartesian axis."""
    k = np.array(axis) / np.linalg.norm(axis)
    a = np.deg2rad(angle_deg)
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    R = np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K
    return [(el, tuple(R @ np.array(xyz))) for el, xyz in atoms]


def displaced(atoms, seed, amplitude=0.05):
    """Random displacements (Angstrom) of all atoms, fixed seed."""
    rng = np.random.default_rng(seed)
    return [(el, tuple(np.array(xyz) + rng.uniform(-amplitude, amplitude, 3))) for el, xyz in atoms]


def linear(elements, z):
    return [(el, (0.0, 0.0, zi)) for el, zi in zip(elements, z)]


h2o = [("O", (0.0, 0.0, 0.0)), ("H", (0.757, 0.0, 0.586)), ("H", (-0.757, 0.0, 0.586))]
nh3 = [("N", (0.0, 0.0, 0.10))] + [("H", p) for p in ring(0.94, 3, z=-0.27)]
nh3_planar = [("N", (0.0, 0.0, 0.0))] + [("H", p) for p in ring(1.00, 3)]
c = 1.09 / np.sqrt(3.0)
ch4 = [("C", (0.0, 0.0, 0.0)), ("H", (c, c, c)), ("H", (-c, -c, c)), ("H", (-c, c, -c)), ("H", (c, -c, -c))]
c2h4 = [("C", (0.667, 0.0, 0.0)), ("C", (-0.667, 0.0, 0.0)), ("H", (1.237, 0.923, 0.0)),
        ("H", (1.237, -0.923, 0.0)), ("H", (-1.237, 0.923, 0.0)), ("H", (-1.237, -0.923, 0.0))]
h2o2 = [("O", (0.0, 0.7375, 0.0)), ("O", (0.0, -0.7375, 0.0)), ("H", (0.531, 0.905, 0.788)),
        ("H", (0.531, -0.905, -0.788))]
benzene = [("C", p) for p in ring(1.397, 6)] + [("H", p) for p in ring(2.481, 6)]
cyclopropane = [("C", p) for p in ring(0.872, 3)]
for x, y, _ in ring(0.872 + 1.09 * np.cos(np.deg2rad(57.5)), 3):
    for sign in (1.0, -1.0):
        cyclopropane.append(("H", (x, y, sign * 1.09 * np.sin(np.deg2rad(57.5)))))
methanol = [("C", (-0.0469, 0.6610, 0.0)), ("O", (-0.0469, -0.7580, 0.0)), ("H", (-1.0863, 0.9760, 0.0)),
            ("H", (0.4380, 1.0717, 0.8890)), ("H", (0.4380, 1.0717, -0.8890)), ("H", (0.8659, -1.0570, 0.0))]
formaldehyde = [("C", (0.0, 0.0, 0.0)), ("O", (0.0, 0.0, 1.21)), ("H", (0.94, 0.0, -0.59)), ("H", (-0.94, 0.0, -0.59))]
h2s = [("S", (0.0, 0.0, 0.0)), ("H", (0.964, 0.0, 0.931)), ("H", (-0.964, 0.0, 0.931))]
sf6 = [("S", (0.0, 0.0, 0.0))] + [("F", tuple(s * 1.57 * np.eye(3)[i])) for i in range(3) for s in (1.0, -1.0)]
hocl = [("O", (0.0, 0.0, 0.0)), ("H", (0.96, 0.0, 0.0)), ("Cl", (-0.380, 1.647, 0.0))]
ethane = [("C", (0.0, 0.0, 0.765)), ("C", (0.0, 0.0, -0.765))] + [("H", p) for p in ring(1.018, 3, z=1.156)] \
    + [("H", p) for p in ring(1.018, 3, z=-1.156, phase_deg=60.0)]
allene = [("C", (0.0, 0.0, 0.0)), ("C", (0.0, 0.0, 1.308)), ("C", (0.0, 0.0, -1.308)), ("H", (0.93, 0.0, 1.868)),
          ("H", (-0.93, 0.0, 1.868)), ("H", (0.0, 0.93, -1.868)), ("H", (0.0, -0.93, -1.868))]
ch3 = [("C", (0.0, 0.0, 0.0))] + [("H", p) for p in ring(1.08, 3)]

# name: atoms, kind of rotor, point group, rotational symmetry number of that point group, and options
#   multiplicity      spin multiplicity 2S+1 (default 1)
#   temperature       K (default of CP2K: 273.15), pressure Pa (default of CP2K: 101325)
#   loose             geometry optimisation with the default convergence thresholds of CP2K
#   fully_periodic    periodic cell of the given length (Angstrom) and keyword FULLY_PERIODIC
#   cell              length of the non-periodic cell (Angstrom, default 15)
#   round_decimals    the tightly optimised geometry is rounded to this number of decimals (Angstrom) before the
#                     vibrational analysis (done by run_all.sh), as a geometry copied from a file or a paper would be
#   frequencies_of    exactly linear case of the same molecule; make_table.py takes its frequencies for the reference
#                     when CP2K prints fewer than 3N-5 frequencies for the linear molecule
CASES = {
    # non-linear molecules
    "h2o": (h2o, "non-linear", "C2v", 2, {}),
    "nh3": (nh3, "non-linear", "C3v", 3, {}),
    "ch4": (ch4, "non-linear", "Td", 12, {}),
    "c2h4": (c2h4, "non-linear", "D2h", 4, {}),
    "h2o2": (h2o2, "non-linear", "C2", 2, {}),
    "benzene": (rotated(benzene), "non-linear", "D6h", 12, {}),
    "cyclopropane": (cyclopropane, "non-linear", "D3h", 6, {}),
    "methanol": (methanol, "non-linear", "Cs", 1, {}),
    "formaldehyde": (formaldehyde, "non-linear", "C2v", 2, {}),
    "h2s": (h2s, "non-linear", "C2v", 2, {}),
    "sf6": (rotated(sf6), "non-linear", "Oh", 24, {}),
    "hocl": (hocl, "non-linear", "Cs", 1, {}),
    "ethane": (ethane, "non-linear", "D3d", 6, {}),
    "allene": (allene, "non-linear", "D2d", 4, {}),
    # other temperatures and pressures
    "h2o_298K": (h2o, "non-linear", "C2v", 2, {"temperature": 298.15}),
    "h2o_1000K": (h2o, "non-linear", "C2v", 2, {"temperature": 1000.0}),
    "h2o_1bar": (h2o, "non-linear", "C2v", 2, {"pressure": 100000.0}),
    "benzene_500K": (rotated(benzene), "non-linear", "D6h", 12, {"temperature": 500.0}),
    "co2_1000K": (linear(["O", "C", "O"], [-1.16, 0.0, 1.16]), "linear", "Dinfh", 2, {"temperature": 1000.0}),
    # start from a distorted geometry, default convergence thresholds of the geometry optimisation
    "h2o_distorted_start": (displaced(h2o, 1), "non-linear", "C2v", 2, {"loose": True}),
    "nh3_distorted_start": (displaced(nh3, 2), "non-linear", "C3v", 3, {"loose": True}),
    "benzene_distorted_start": (displaced(rotated(benzene), 3), "non-linear", "D6h", 12, {"loose": True}),
    # open-shell molecules
    "ch3_radical": (ch3, "non-linear", "D3h", 6, {"multiplicity": 2}),
    "o2_triplet": (linear(["O", "O"], [0.0, 1.21]), "linear", "Dinfh", 2, {"multiplicity": 3}),
    # transition state (one imaginary frequency): planar NH3
    "nh3_planar_transition_state": (nh3_planar, "non-linear", "D3h", 6, {}),
    # linear molecules
    "h2": (linear(["H", "H"], [0.0, 0.74]), "linear", "Dinfh", 2, {}),
    "n2": (linear(["N", "N"], [0.0, 1.10]), "linear", "Dinfh", 2, {}),
    "co": (linear(["C", "O"], [0.0, 1.13]), "linear", "Cinfv", 1, {}),
    "co2": (rotated(linear(["O", "C", "O"], [-1.16, 0.0, 1.16])), "linear", "Dinfh", 2, {}),
    "hcn": (rotated(linear(["H", "C", "N"], [-1.07, 0.0, 1.156])), "linear", "Cinfv", 1, {}),
    "c2h2": (linear(["H", "C", "C", "H"], [-1.66, -0.60, 0.60, 1.66]), "linear", "Dinfh", 2, {}),
    "n2o": (linear(["N", "N", "O"], [-1.13, 0.0, 1.19]), "linear", "Cinfv", 1, {}),
    "hf": (linear(["H", "F"], [0.0, 0.92]), "linear", "Cinfv", 1, {}),
    "hcl": (rotated(linear(["H", "Cl"], [0.0, 1.27])), "linear", "Cinfv", 1, {}),
    # single atoms: no rotation, no vibration
    "he_atom": ([("He", (0.0, 0.0, 0.0))], "atom", "-", 1, {}),
    "ar_atom": ([("Ar", (0.0, 0.0, 0.0))], "atom", "-", 1, {}),
    # one H2O per periodic cell of 4 Angstrom with FULLY_PERIODIC: the three rotations stay among the vibrations
    "h2o_fully_periodic": (displaced(h2o, 4), "rotations kept", "-", 1, {"fully_periodic": 4.0}),
}

# Added on 22 Dec 2026 after a review: linear molecules that are not exactly linear in the input. None of them lies
# along a Cartesian axis. The 37 cases above are unchanged.
hcn_rotated = rotated(linear(["H", "C", "N"], [-1.07, 0.0, 1.156]))
c2h2_rotated = rotated(linear(["H", "C", "C", "H"], [-1.66, -0.60, 0.60, 1.66]))
co2_rotated = rotated(linear(["O", "C", "O"], [-1.16, 0.0, 1.16]))
for molecule, atoms, point_group, sigma, seed in (("hcn", hcn_rotated, "Cinfv", 1, 5), ("c2h2", c2h2_rotated, "Dinfh", 2, 6),
                                                  ("co2", co2_rotated, "Dinfh", 2, 7)):
    CASES[f"{molecule}_rounded_6_decimals"] = (atoms, "linear", point_group, sigma,
                                               {"round_decimals": 6, "frequencies_of": molecule})
    CASES[f"{molecule}_rounded_3_decimals"] = (atoms, "linear", point_group, sigma,
                                               {"round_decimals": 3, "frequencies_of": molecule})
    CASES[f"{molecule}_distorted_start"] = (displaced(atoms, seed), "linear", point_group, sigma,
                                            {"loose": True, "frequencies_of": molecule})

# Added on 22 Dec 2026 after a second review: a long linear molecule with soft bending vibrations (the polyyne C8H2,
# 11 Angstrom), exactly linear and, not along a Cartesian axis, optimised from a distorted start with the default
# thresholds. It shows how far from the axis the atoms of a floppy linear molecule are after such an optimisation.
c8h2 = linear(["H"] + 8 * ["C"] + ["H"], [-5.535, -4.475, -3.265, -1.895, -0.685, 0.685, 1.895, 3.265, 4.475, 5.535])
CASES["c8h2"] = (c8h2, "linear", "Dinfh", 2, {})
CASES["c8h2_distorted_start"] = (displaced(rotated(c8h2), 8), "linear", "Dinfh", 2,
                                 {"loose": True, "frequencies_of": "c8h2"})
# The same for the polyyne C16H2 (21 Angstrom), whose softest bending vibrations are still softer.
c16h2 = linear(["H"] + 16 * ["C"] + ["H"],
               [-10.695, -9.635, -8.425, -7.055, -5.845, -4.475, -3.265, -1.895, -0.685,
                0.685, 1.895, 3.265, 4.475, 5.845, 7.055, 8.425, 9.635, 10.695])
CASES["c16h2"] = (c16h2, "linear", "Dinfh", 2, {"cell": 30.0})
CASES["c16h2_distorted_start"] = (displaced(rotated(c16h2), 9), "linear", "Dinfh", 2,
                                  {"loose": True, "frequencies_of": "c16h2", "cell": 30.0})

# Added after the first results (the symmetry number of the three "distorted_start" cases was printed as 1):
# every molecule is also run with these values of VIBRATIONAL_ANALYSIS%EPS_SYMMETRY (default of CP2K: 1.0E-4)
EPS_SYMMETRY_SCAN = ("1.0E-3", "1.0E-2", "1.0E-1")

# Added on 22 Dec 2026 with the nearly linear cases: short molecular dynamics runs (10 steps, NVT with a Nose-Hoover
# thermostat or NVE), because the routine that counts the rotations also gives the number of degrees of freedom of a
# molecular dynamics run. name: atoms, ensemble, cell (None: PERIODIC NONE, 15 Angstrom; a number: periodic cell).
def rounded(atoms, decimals):
    return [(el, tuple(round(x, decimals) for x in xyz)) for el, xyz in atoms]


h2o_and_co2 = h2o + [(el, (x + 4.0, y + 0.5, z)) for el, (x, y, z) in co2_rotated]
MD_CASES = {
    "h2o_nvt": (h2o, "NVT", None),
    "h2o_nve": (h2o, "NVE", None),
    "benzene_nvt": (rotated(benzene), "NVT", None),
    "h2o_and_co2_nvt": (h2o_and_co2, "NVT", None),
    "hcn_exactly_linear_nvt": (hcn_rotated, "NVT", None),
    "hcn_rounded_3_decimals_nvt": (rounded(hcn_rotated, 3), "NVT", None),
    "hcn_rounded_3_decimals_nve": (rounded(hcn_rotated, 3), "NVE", None),
    "c2h2_rounded_6_decimals_nvt": (rounded(c2h2_rotated, 6), "NVT", None),
    "h2o_periodic_nvt": (h2o, "NVT", 8.0),
    "hcn_rounded_3_decimals_periodic_nvt": (rounded(hcn_rotated, 3), "NVT", 8.0),
}

MOLECULAR_DYNAMICS = """
&MOTION
  &MD
    ENSEMBLE {ensemble}
    STEPS 10
    TEMPERATURE 300.0
    TIMESTEP 0.5
{thermostat}
  &END MD
&END MOTION
"""

THERMOSTAT = """    &THERMOSTAT
      TYPE NOSE
      &NOSE
        TIMECON 100.0
      &END NOSE
    &END THERMOSTAT"""

TEMPLATE = """&GLOBAL
  PRINT_LEVEL MEDIUM
  PROJECT {project}
  RUN_TYPE {run_type}
&END GLOBAL
{motion}
&FORCE_EVAL
  METHOD Quickstep
  &DFT
    MULTIPLICITY {multiplicity}
    {uks}
    &QS
      METHOD xTB
      &XTB
        GFN_TYPE 1
      &END XTB
    &END QS
    &SCF
      EPS_SCF 1.0E-9
      MAX_SCF 30
      SCF_GUESS MOPAC
      &OT
        MINIMIZER DIIS
        PRECONDITIONER FULL_SINGLE_INVERSE
      &END OT
      &OUTER_SCF
        EPS_SCF 1.0E-9
        MAX_SCF 10
      &END OUTER_SCF
    &END SCF
  &END DFT
  &SUBSYS
    &CELL
      ABC [angstrom] {cell} {cell} {cell}
      PERIODIC {periodic}
    &END CELL
    &COORD
{coord}
    &END COORD
  &END SUBSYS
&END FORCE_EVAL
"""

GEO_OPT_TIGHT = """
&MOTION
  &GEO_OPT
    MAX_DR 1.0E-5
    MAX_FORCE 1.0E-6
    MAX_ITER 500
    OPTIMIZER BFGS
    RMS_DR 1.0E-5
    RMS_FORCE 1.0E-6
  &END GEO_OPT
&END MOTION
"""

GEO_OPT_DEFAULT_THRESHOLDS = """
&MOTION
  &GEO_OPT
    MAX_ITER 500
    OPTIMIZER BFGS
  &END GEO_OPT
&END MOTION
"""

VIBRATIONAL_ANALYSIS = """
&VIBRATIONAL_ANALYSIS
  DX 0.001
{keywords}
  &PRINT
    &ROTATIONAL_INFO ON
    &END ROTATIONAL_INFO
  &END PRINT
&END VIBRATIONAL_ANALYSIS
"""


def main():
    for name, (atoms, _, _, _, opt) in CASES.items():
        folder = os.path.join(HERE, "cases", name)
        os.makedirs(folder, exist_ok=True)
        multiplicity = opt.get("multiplicity", 1)
        periodic = "fully_periodic" in opt
        common = dict(multiplicity=multiplicity, uks="UKS" if multiplicity > 1 else "# closed shell",
                      cell=opt.get("fully_periodic", opt.get("cell", 15.0)),
                      periodic="XYZ" if periodic else "NONE")
        coord = "\n".join(f"      {el:2s} {x:16.10f} {y:16.10f} {z:16.10f}" for el, (x, y, z) in atoms)
        keywords = ["  THERMOCHEMISTRY"]
        if "temperature" in opt:
            keywords.append(f"  TC_TEMPERATURE [K] {opt['temperature']}")
        if "pressure" in opt:
            keywords.append(f"  TC_PRESSURE [Pa] {opt['pressure']}")
        if periodic:
            keywords.append("  FULLY_PERIODIC")
        vib = VIBRATIONAL_ANALYSIS.format(keywords="\n".join(keywords))
        if "round_decimals" in opt:
            with open(os.path.join(folder, "round_decimals"), "w") as f:
                f.write(f"{opt['round_decimals']}\n")
        if len(atoms) > 1:
            motion = GEO_OPT_DEFAULT_THRESHOLDS if opt.get("loose") else GEO_OPT_TIGHT
            with open(os.path.join(folder, "geo_opt.inp"), "w") as f:
                f.write(TEMPLATE.format(project="geo_opt", run_type="GEO_OPT", motion=motion, coord=coord, **common))
            # the run script writes the last step of the geometry optimisation into optimised_geometry.coord
            vib_coord = "      @INCLUDE 'optimised_geometry.coord'"
        else:
            vib_coord = coord
        with open(os.path.join(folder, "vib.inp"), "w") as f:
            f.write(TEMPLATE.format(project="vib", run_type="VIBRATIONAL_ANALYSIS", motion=vib, coord=vib_coord,
                                    **common))
        if len(atoms) > 1:
            for eps in EPS_SYMMETRY_SCAN:
                vib = VIBRATIONAL_ANALYSIS.format(keywords="\n".join(keywords + [f"  EPS_SYMMETRY {eps}"]))
                with open(os.path.join(folder, f"vib_eps_symmetry_{eps}.inp"), "w") as f:
                    f.write(TEMPLATE.format(project="vib", run_type="VIBRATIONAL_ANALYSIS", motion=vib,
                                            coord=vib_coord, **common))
    print(f"{len(CASES)} cases written")
    for name, (atoms, ensemble, cell) in MD_CASES.items():
        folder = os.path.join(HERE, "cases_molecular_dynamics", name)
        os.makedirs(folder, exist_ok=True)
        coord = "\n".join(f"      {el:2s} {x:16.10f} {y:16.10f} {z:16.10f}" for el, (x, y, z) in atoms)
        motion = MOLECULAR_DYNAMICS.format(ensemble=ensemble, thermostat=THERMOSTAT if ensemble == "NVT" else "")
        with open(os.path.join(folder, "md.inp"), "w") as f:
            f.write(TEMPLATE.format(project="md", run_type="MD", motion=motion, coord=coord, multiplicity=1,
                                    uks="# closed shell", cell=cell or 15.0, periodic="XYZ" if cell else "NONE"))
    print(f"{len(MD_CASES)} molecular dynamics cases written")


if __name__ == "__main__":
    main()
