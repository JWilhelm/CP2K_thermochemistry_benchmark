#!/usr/bin/env python3
"""Compare the thermochemistry printed by CP2K (current CP2K master and the pull request) with the
rigid-rotor harmonic-oscillator formulas evaluated here, and write table_all_cases.md.

Reference formulas: J. W. Ochterski, "Thermochemistry in Gaussian" (Gaussian, Inc., 2000),
https://gaussian.com/thermo/, sections 2.1-2.4 (see README.md, where they are written out).
The reference uses the optimised geometry and the atomic masses of CP2K (moments of inertia), the
rotational symmetry number of the point group of the molecule, the spin multiplicity, and the
vibrational frequencies printed in the same CP2K output.
"""
import math
import os
import re
import numpy as np
from make_inputs import CASES, EPS_SYMMETRY_SCAN

HERE = os.path.dirname(os.path.abspath(__file__))

# CODATA 2018
K_BOLTZMANN = 1.380649e-23  # J/K
H_PLANCK = 6.62607015e-34  # J s
N_AVOGADRO = 6.02214076e23  # 1/mol
C_LIGHT_CM = 2.99792458e10  # cm/s
ATOMIC_MASS_UNIT = 1.66053906660e-27  # kg
ELECTRON_MASS = 9.1093837015e-31  # kg
BOHR = 0.529177210903e-10  # m
R_GAS = K_BOLTZMANN * N_AVOGADRO  # J/(mol K)

# atomic masses of CP2K (src/common/periodic_table.F), u
MASS = {"H": 1.00794, "He": 4.002602, "C": 12.0107, "N": 14.0067, "O": 15.9994, "F": 18.9984032, "S": 32.065,
        "Cl": 35.453, "Ar": 39.948}

DEFAULT_TEMPERATURE = 273.15  # K, default of TC_TEMPERATURE
DEFAULT_PRESSURE = 101325.0  # Pa, default of TC_PRESSURE
# builds: the current CP2K master; the pull request; and, for nine nearly linear cases only, an earlier state of the
# pull request in which a linear molecule with slightly inaccurate coordinates was not yet counted as linear
LABELS = ("current_master", "pull_request", "thermochemistry_fix_alone")
TITLE = {"current_master": "current CP2K master", "pull_request": "pull request",
         "thermochemistry_fix_alone": "pull request without the test for nearly linear molecules"}
COUNTED = LABELS[:2]  # the third build was run for nine nearly linear cases only
# a printed value counts as right if it agrees with the reference within these tolerances
TOLERANCE = {"S": 0.01, "H": 0.01, "G": 0.01, "Cp": 0.01}  # J/(mol K), kJ/mol, kJ/mol, J/(mol K)
QUANTITY = {"S": "Entropy [J/(mol K)]", "H": "Enthalpy correction H-U [kJ/mol]",
            "G": "Gibbs energy correction [kJ/mol]", "Cp": "Heat capacity [J/(mol K)]"}


def read_geometry(folder, atoms_of_input):
    path = os.path.join(folder, "optimised_geometry.coord")
    if not os.path.exists(path):
        return [el for el, _ in atoms_of_input], np.array([xyz for _, xyz in atoms_of_input])
    rows = [line.split() for line in open(path) if line.strip()]
    return [r[0] for r in rows], np.array([[float(x) for x in r[1:4]] for r in rows])


def moments_of_inertia(elements, coordinates):
    """Principal moments of inertia in kg m^2, ascending."""
    m = np.array([MASS[el] for el in elements]) * ATOMIC_MASS_UNIT
    r = (coordinates - (m[:, None] * coordinates).sum(0) / m.sum()) * 1.0e-10
    tensor = np.zeros((3, 3))
    for mi, ri in zip(m, r):
        tensor += mi * (np.dot(ri, ri) * np.eye(3) - np.outer(ri, ri))
    return np.linalg.eigvalsh(tensor)


def rotation(kind, inertia, sigma, temperature):
    """q_rot, S_rot [J/(mol K)], E_rot [kJ/mol], C_rot [J/(mol K)] of the rigid rotor."""
    x = 8.0 * math.pi**2 * inertia * K_BOLTZMANN * temperature / H_PLANCK**2  # T/Theta_r for each axis
    if kind == "non-linear":
        q = math.sqrt(math.pi * x[0] * x[1] * x[2]) / sigma
        return q, R_GAS * (math.log(q) + 1.5), 1.5 * R_GAS * temperature / 1000.0, 1.5 * R_GAS
    if kind == "linear":
        q = x[2] / sigma
        return q, R_GAS * (math.log(q) + 1.0), R_GAS * temperature / 1000.0, R_GAS
    return 1.0, 0.0, 0.0, 0.0  # atom, or rotations kept among the vibrations


def reference(kind, elements, coordinates, sigma, multiplicity, temperature, pressure, frequencies):
    """Entropy [J/(mol K)], H-U [kJ/mol], Gibbs correction [kJ/mol], heat capacity C_p [J/(mol K)]."""
    mass = sum(MASS[el] for el in elements) * ATOMIC_MASS_UNIT
    q_trans = (2.0 * math.pi * mass * K_BOLTZMANN * temperature / H_PLANCK**2) ** 1.5 * K_BOLTZMANN * temperature / pressure
    entropy = R_GAS * (math.log(q_trans) + 2.5) + R_GAS * math.log(multiplicity)
    enthalpy = 2.5 * R_GAS * temperature / 1000.0  # 3/2 RT translation + RT (pV)
    heat_capacity = 2.5 * R_GAS
    _, s_rot, e_rot, c_rot = rotation(kind, moments_of_inertia(elements, coordinates), sigma, temperature)
    entropy += s_rot
    enthalpy += e_rot
    heat_capacity += c_rot
    for nu in frequencies:
        if nu <= 0.0:
            continue  # imaginary frequencies are left out (Ochterski, section 2.4)
        x = H_PLANCK * C_LIGHT_CM * nu / (K_BOLTZMANN * temperature)
        entropy += R_GAS * (x / math.expm1(x) - math.log(-math.expm1(-x)))
        enthalpy += R_GAS * temperature / 1000.0 * x * (0.5 + 1.0 / math.expm1(x))
        heat_capacity += R_GAS * x**2 * math.exp(x) / math.expm1(x) ** 2
    return {"S": entropy, "H": enthalpy, "G": enthalpy - temperature * entropy / 1000.0, "Cp": heat_capacity}


def read_cp2k(folder, label):
    """Printed thermochemistry, frequencies, symmetry number and rotational information of one run."""
    path = os.path.join(folder, f"vib_{label}.out")
    if not os.path.exists(path):
        return None
    text = open(path, errors="replace").read()
    result = {"ended": "PROGRAM ENDED" in text, "frequencies": [], "printed": {}}
    for line in text.splitlines():
        if line.startswith(" VIB|Frequency (cm^-1)"):
            result["frequencies"] += [float(x) for x in line.split()[2:]]
    patterns = {"sigma": r"Symmetry number:\s+(\S+)", "S": r"Entropy \[kJ/\(mol K\)\]:\s+(\S+)",
                "H": r"Enthalpy correction \(H-U\) \[kJ/mol\]:\s+(\S+)", "G": r"Gibbs energy correction \[kJ/mol\]:\s+(\S+)",
                "Cp": r"Heat capacity \[kJ/\(mol\*K\)\]:\s+(\S+)"}
    for key, pattern in patterns.items():
        match = re.search(pattern, text)
        if match:
            try:
                value = float(match.group(1))
            except ValueError:
                value = float("nan")  # e.g. a field of asterisks
            result["printed"][key] = value * (1000.0 if key in ("S", "Cp") else 1.0)
    info = os.path.join(folder, f"vib_{label}.rotational_info")
    if os.path.exists(info):
        for line in open(info):
            if "Eigenvalues" in line:
                result["inertia_au"] = [float(x) for x in line.split()[2:5]]
            if "rotovibrational vectors" in line:
                result["removed_rotations"] = int(line.split()[-1]) - 3
    return result


def expected_number_of_frequencies(kind, natoms):
    """3N-6 for a non-linear molecule, 3N-5 for a linear one, 3N-3 if the rotations stay among the vibrations."""
    return 3 * natoms - {"non-linear": 6, "linear": 5, "rotations kept": 3, "atom": 3}[kind]


def fmt(value, digits=3):
    if value is None:
        return "not printed"
    if math.isnan(value):
        return "NaN"
    if math.isinf(value):
        return "-Infinity" if value < 0 else "Infinity"
    return f"{value:.{digits}f}"


def main():
    lines = ["# Table of all test cases", "",
             "Written by make_table.py. Reference = rigid-rotor harmonic-oscillator formulas of README.md, evaluated",
             "by make_table.py from the optimised geometry, the atomic masses of CP2K, the rotational symmetry number",
             "of the point group, the spin multiplicity and the vibrational frequencies printed in the same output.",
             "A printed value counts as right if it agrees with the reference within 0.01 J/(mol K) or 0.01 kJ/mol.",
             "A case counts as right if CP2K prints the expected number of vibrational frequencies (3N-6 for a",
             "non-linear molecule, 3N-5 for a linear one) and all four printed quantities are right. If a linear",
             "molecule is printed with 3N-6 frequencies, one bending vibration is missing; the reference then takes",
             "the frequencies of the exactly linear case of the same molecule (current CP2K master).",
             "The reference of a build is evaluated with the frequencies printed by this build. The column 'reference'",
             "shows the one of the current CP2K master; where the reference of another build differs from it (cases in",
             "which the pull request brings back a bending vibration), it is given in brackets behind the deviation.", ""]
    rows = {}
    for name, (atoms, kind, point_group, sigma, opt) in CASES.items():
        folder = os.path.join(HERE, "cases", name)
        elements, coordinates = read_geometry(folder, atoms)
        temperature = opt.get("temperature", DEFAULT_TEMPERATURE)
        pressure = opt.get("pressure", DEFAULT_PRESSURE)
        multiplicity = opt.get("multiplicity", 1)
        row = {"kind": kind, "point_group": point_group, "sigma": sigma, "temperature": temperature,
               "inertia": moments_of_inertia(elements, coordinates), "runs": {},
               "expected_frequencies": expected_number_of_frequencies(kind, len(elements))}
        for label in LABELS:
            run = read_cp2k(folder, label)
            if run is not None:
                run["count_right"] = len(run["frequencies"]) == row["expected_frequencies"]
                frequencies = run["frequencies"]
                if not run["count_right"] and "frequencies_of" in opt:
                    frequencies = read_cp2k(os.path.join(HERE, "cases", opt["frequencies_of"]), "current_master")["frequencies"]
                run["reference"] = reference(kind, elements, coordinates, sigma, multiplicity, temperature, pressure,
                                             frequencies)
                run["imaginary"] = sum(1 for nu in run["frequencies"] if nu <= 0.0)
                run["right"] = bool(run["printed"]) and run["count_right"] and all(
                    key in run["printed"] and abs(run["printed"][key] - run["reference"][key]) < TOLERANCE[key]
                    for key in TOLERANCE)
            row["runs"][label] = run
        rows[name] = row

    # counts
    lines += ["## Counts", ""]
    with_thermochemistry = [n for n, r in rows.items() if r["kind"] != "atom"]
    for label in COUNTED:
        right = [n for n in with_thermochemistry if rows[n]["runs"][label] and rows[n]["runs"][label]["right"]]
        wrong = [n for n in with_thermochemistry if n not in right]
        lines.append(f"- {TITLE[label]}: all four printed quantities right in {len(right)} of {len(with_thermochemistry)} "
                     f"cases with a molecule. Not right: {', '.join(wrong) if wrong else 'none'}.")
        for kind in ("non-linear", "linear", "rotations kept"):
            subset = [n for n in with_thermochemistry if rows[n]["kind"] == kind]
            lines.append(f"  - {kind}: right in {len([n for n in subset if n in right])} of {len(subset)}")
    atoms_cases = [n for n, r in rows.items() if r["kind"] == "atom"]
    lines += [f"- Single atoms ({', '.join(atoms_cases)}): CP2K prints no thermochemistry for a single atom, "
              "with and without the pull request; these cases are listed but not counted.", ""]
    nearly_linear = [n for n in rows if rows[n]["runs"]["thermochemistry_fix_alone"]]
    right = [n for n in nearly_linear if rows[n]["runs"]["thermochemistry_fix_alone"]["right"]]
    lines += [f"- {TITLE['thermochemistry_fix_alone']} (run for the {len(nearly_linear)} nearly linear cases only): "
              f"right in {len(right)} of {len(nearly_linear)}.", ""]

    # number of vibrational frequencies
    lines += ["## Number of removed rotations and of vibrational frequencies", "",
              "| case | rotor | atoms | frequencies expected | " + " | ".join(
                  f"{TITLE[label]}: rotations removed / frequencies printed" for label in LABELS) + " |",
              "|---|---|---|---|" + "---|" * len(LABELS)]
    for name, row in rows.items():
        cells = [name, row["kind"], str(len(CASES[name][0])), str(row["expected_frequencies"])]
        for label in LABELS:
            run = row["runs"][label]
            cells.append("not run" if run is None else f"{run.get('removed_rotations', '-')} / {len(run['frequencies'])}")
        lines.append("| " + " | ".join(cells) + " |")
    lines.append("")

    # one table per printed quantity
    for key, title in QUANTITY.items():
        lines += [f"## {title}", "",
                  "| case | rotor | T [K] | reference | " + " | ".join(f"{TITLE[label]} | deviation" for label in LABELS) + " |",
                  "|---|---|---|---|" + "---|---|" * len(LABELS)]
        for name, row in rows.items():
            cells = [name, row["kind"], f"{row['temperature']:.2f}"]
            available = [row["runs"][label] for label in LABELS if row["runs"][label] is not None]
            cells.append(fmt(available[0]["reference"][key]) if available else "-")
            for label in LABELS:
                run = row["runs"][label]
                if run is None:
                    cells += ["not run", "-"]
                    continue
                printed = run["printed"].get(key)
                cells.append(fmt(printed))
                deviation = fmt(printed - run["reference"][key]) if printed is not None else "-"
                if fmt(run["reference"][key]) != fmt(available[0]["reference"][key]):
                    deviation += f" (reference {fmt(run['reference'][key])})"
                cells.append(deviation)
            lines.append("| " + " | ".join(cells) + " |")
        lines.append("")

    # rotational part and where the deviation of the current master comes from
    lines += ["## Rotational part and origin of the entropy deviation of the current CP2K master", "",
              "Moments of inertia from make_table.py (optimised geometry, CP2K masses), in atomic units",
              "(electron mass x bohr^2) as printed by CP2K under `ROT| Eigenvalues`, and their product in (kg m^2)^3,",
              "the quantity that the current CP2K master compares with 1 to decide whether a molecule is non-linear.",
              "'linear formula' = R (ln q + 1) with q from the largest moment of inertia only.",
              "Deviation of the printed entropy = (a) linear formula used for a non-linear molecule",
              "+ (b) printed symmetry number differs from the one of the point group + (c) rest (spin multiplicity,",
              "NaN, -Infinity, and for the nearly linear cases the missing bending vibration).", "",
              "| case | point group | sigma | sigma printed (master / pull request) | rotations removed by CP2K "
              "| moments of inertia [a.u.] | product [(kg m^2)^3] | q_rot reference | S_rot reference [J/(mol K)] "
              "| S_rot linear formula [J/(mol K)] | deviation of S, master [J/(mol K)] | (a) | (b) | (c) |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    to_au = 1.0 / (ELECTRON_MASS * BOHR**2)
    for name, row in rows.items():
        inertia = row["inertia"]
        q_ref, s_ref, _, _ = rotation(row["kind"], inertia, row["sigma"], row["temperature"])
        master, fix = row["runs"]["current_master"], row["runs"]["pull_request"]
        sigma_printed = " / ".join(fmt(run["printed"].get("sigma"), 0) if run else "not run" for run in (master, fix))
        removed = master.get("removed_rotations", "-") if master else "-"
        cells = [name, row["point_group"], str(row["sigma"]), sigma_printed, str(removed),
                 ", ".join(f"{x * to_au:.1f}" for x in inertia), f"{np.prod(inertia):.1e}", fmt(q_ref), fmt(s_ref)]
        if row["kind"] == "non-linear":
            _, s_linear, _, _ = rotation("linear", inertia, row["sigma"], row["temperature"])
            cells.append(fmt(s_linear))
        else:
            s_linear = s_ref
            cells.append("-")
        if master and "S" in master["printed"]:
            deviation = master["printed"]["S"] - master["reference"]["S"]
            part_a = s_linear - s_ref
            sigma_cp2k = master["printed"].get("sigma", float("nan"))
            part_b = R_GAS * math.log(row["sigma"] / sigma_cp2k) if row["kind"] != "rotations kept" else 0.0
            cells += [fmt(deviation), fmt(part_a), fmt(part_b), fmt(deviation - part_a - part_b)]
        else:
            cells += ["-", "-", "-", "-"]
        lines.append("| " + " | ".join(cells) + " |")
    lines.append("")

    # symmetry number against EPS_SYMMETRY
    lines += ["## Printed symmetry number for other values of EPS_SYMMETRY (pull request)", "",
              "Default of CP2K: EPS_SYMMETRY 1.0E-4. Added after the first results, see README.md.", "",
              "| case | point group | sigma | default 1.0E-4 | " + " | ".join(EPS_SYMMETRY_SCAN) + " |",
              "|---|---|---|---|" + "---|" * len(EPS_SYMMETRY_SCAN)]
    for name, row in rows.items():
        if row["kind"] == "atom":
            continue
        fix = row["runs"]["pull_request"]
        cells = [name, row["point_group"], str(row["sigma"]), fmt(fix["printed"].get("sigma"), 0) if fix else "no output"]
        for eps in EPS_SYMMETRY_SCAN:
            path = os.path.join(HERE, "cases", name, f"vib_eps_symmetry_{eps}.out")
            match = re.search(r"Symmetry number:\s+(\S+)", open(path).read()) if os.path.exists(path) else None
            cells.append(match.group(1) if match else "no output")
        lines.append("| " + " | ".join(cells) + " |")
    lines.append("")

    # imaginary frequencies
    lines += ["## Imaginary frequencies", "",
              "| case | run | number of frequencies | of these not positive | lowest [1/cm] |", "|---|---|---|---|---|"]
    for name, row in rows.items():
        for label in LABELS:
            run = row["runs"][label]
            if run and run["frequencies"]:
                lines.append(f"| {name} | {TITLE[label]} | {len(run['frequencies'])} | {run['imaginary']} | "
                             f"{min(run['frequencies']):.2f} |")
    lines.append("")
    with open(os.path.join(HERE, "table_all_cases.md"), "w") as f:
        f.write("\n".join(lines))
    print("\n".join(lines[:16]))


if __name__ == "__main__":
    main()
