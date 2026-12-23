#!/usr/bin/env python3
"""Which quantity separates a linear molecule with slightly wrong coordinates from a thin non-linear molecule?

For every molecule the script prints the smallest and the largest principal moment of inertia, their ratio, and the
largest distance of an atom from the principal axis of the smallest moment (the molecular axis of a linear molecule).
Three groups:
  1. linear molecules whose atoms are displaced at random by up to 0.001, 0.01 and 0.05 Angstrom in x, y and z
     (200 random draws each, fixed seeds; the largest value of the 200 draws is printed);
  2. non-linear molecules that are long and thin, built here from standard bond lengths and angles;
  3. all geometries of the test set (cases/<name>/optimised_geometry.coord).
Writes table_nearly_linear_molecules.md.
"""
import os
import numpy as np
from make_inputs import CASES
from make_table import MASS, read_geometry

HERE = os.path.dirname(os.path.abspath(__file__))
MASS = dict(MASS, I=126.90447)
ATOMIC_UNIT_PER_U_ANGSTROM2 = 1822.888486 / 0.529177210903**2  # electron mass x bohr^2 per u x Angstrom^2
NUMBER_OF_RANDOM_DRAWS = 200
DISPLACEMENTS = (0.001, 0.01, 0.05)  # Angstrom


def measures(elements, coordinates):
    """Smallest and largest moment of inertia [u Angstrom^2] and largest distance of an atom from the axis of the
    smallest moment [Angstrom]."""
    m = np.array([MASS[el] for el in elements])
    r = np.asarray(coordinates, dtype=float)
    r = r - (m[:, None] * r).sum(0) / m.sum()
    tensor = np.zeros((3, 3))
    for mi, ri in zip(m, r):
        tensor += mi * (np.dot(ri, ri) * np.eye(3) - np.outer(ri, ri))
    moments, axes = np.linalg.eigh(tensor)
    distance = np.linalg.norm(np.cross(r, axes[:, 0]), axis=1).max()
    length = max(np.linalg.norm(a - b) for a in r for b in r)
    return max(moments[0], 0.0), moments[2], distance, length


def on_a_line(elements, bonds):
    z = np.concatenate([[0.0], np.cumsum(bonds)])
    return list(elements), np.array([[0.0, 0.0, zi] for zi in z])


def polyyne(n_triple_bonds):
    """H-(C≡C)n-H"""
    elements = ["H"] + ["C"] * (2 * n_triple_bonds) + ["H"]
    bonds = [1.06] + [1.21 if i % 2 == 0 else 1.37 for i in range(2 * n_triple_bonds - 1)] + [1.06]
    return on_a_line(elements, bonds)


def planar_chain(elements, bonds, angles_deg):
    """Atoms in the xz plane from bond lengths and bond angles; every bend goes to the other side (trans)."""
    r = [np.zeros(3), np.array([0.0, 0.0, bonds[0]])]
    side = 1.0
    for bond, angle in zip(bonds[1:], angles_deg):
        back = (r[-2] - r[-1]) / np.linalg.norm(r[-2] - r[-1])
        a = np.deg2rad(angle)
        normal = np.array([side * back[2], 0.0, -side * back[0]])
        r.append(r[-1] + bond * (np.cos(a) * back + np.sin(a) * normal))
        side = -side
    return list(elements), np.array(r)


def cumulene_carbene(n_carbon):
    """H2C=C=...=C: with the two H atoms 0.93 Angstrom away from the carbon axis"""
    elements, r = on_a_line(["C"] * n_carbon, [1.30] * (n_carbon - 1))
    half_angle = np.deg2rad(59.0)
    h = [[s * 1.09 * np.sin(half_angle), 0.0, -1.09 * np.cos(half_angle)] for s in (1.0, -1.0)]
    return elements + ["H", "H"], np.vstack([r, h])


def dimethyl_polyyne(n_triple_bonds):
    """H3C-(C≡C)n-CH3"""
    bonds = [1.46] + [1.21 if i % 2 == 0 else 1.37 for i in range(2 * n_triple_bonds - 1)] + [1.46]
    elements, r = on_a_line(["C"] * (2 * n_triple_bonds + 2), bonds)
    tilt = np.deg2rad(110.5)
    h = []
    for end, direction in ((r[0], 1.0), (r[-1], -1.0)):
        for phi in np.deg2rad([0.0, 120.0, 240.0]):
            h.append(end + 1.09 * np.array([np.sin(tilt) * np.cos(phi), np.sin(tilt) * np.sin(phi), direction * np.cos(tilt)]))
    return elements + ["H"] * 6, np.vstack([r, h])


def backbone_from_internal_coordinates(n_atoms, bond, angle_deg, dihedral_deg):
    """Chain with one bond length, bond angle and dihedral angle (180: planar zigzag, other values: helix)."""
    a, d = np.deg2rad(angle_deg), np.deg2rad(dihedral_deg)
    r = [np.zeros(3), np.array([bond, 0.0, 0.0]),
         np.array([bond - bond * np.cos(a), bond * np.sin(a), 0.0])]
    for _ in range(n_atoms - 3):
        b1, b2 = r[-2] - r[-3], r[-1] - r[-2]
        b2 /= np.linalg.norm(b2)
        n = np.cross(b1, b2)
        n /= np.linalg.norm(n)
        m = np.cross(n, b2)
        r.append(r[-1] + bond * (-np.cos(a) * b2 + np.sin(a) * np.cos(d) * m + np.sin(a) * np.sin(d) * n))
    return np.array(r)


def with_hydrogens(backbone_elements, r):
    """Two H atoms on every backbone C, one more on a C at the end of the chain, one on an O at the end."""
    elements, atoms = list(backbone_elements), list(r)
    n = len(r)
    for i, el in enumerate(backbone_elements):
        previous = r[i - 1] if i > 0 else 2.0 * r[i] - r[i + 1] + (r[i + 2] - r[i + 1])
        following = r[i + 1] if i < n - 1 else 2.0 * r[i] - r[i - 1] + (r[i - 2] - r[i - 1])
        if el == "C":
            bisector = 2.0 * r[i] - previous - following
            bisector /= np.linalg.norm(bisector)
            normal = np.cross(previous - r[i], following - r[i])
            normal /= np.linalg.norm(normal)
            for sign in (1.0, -1.0):
                atoms.append(r[i] + 1.10 * (np.cos(np.deg2rad(53.5)) * bisector + sign * np.sin(np.deg2rad(53.5)) * normal))
                elements.append("H")
        if i in (0, n - 1):
            missing_neighbour = previous if i == 0 else following
            direction = (missing_neighbour - r[i]) / np.linalg.norm(missing_neighbour - r[i])
            atoms.append(r[i] + (1.10 if el == "C" else 0.96) * direction)
            elements.append("H")
    return elements, np.array(atoms)


def alkane(n_carbon):
    return with_hydrogens(["C"] * n_carbon, backbone_from_internal_coordinates(n_carbon, 1.53, 112.0, 180.0))


def polyoxymethylene_helix(n_units):
    """H-(CH2-O)n-H, all dihedral angles 78 degrees (the helix of the crystalline polymer)"""
    return with_hydrogens(["C", "O"] * n_units, backbone_from_internal_coordinates(2 * n_units, 1.42, 112.0, 78.0))


def bent_co2(angle_deg):
    return planar_chain(["O", "C", "O"], [1.16, 1.16], [angle_deg])


LINEAR = {
    "HCN": on_a_line(["H", "C", "N"], [1.07, 1.156]),
    "C2H2": on_a_line(["H", "C", "C", "H"], [1.06, 1.20, 1.06]),
    "CO2": on_a_line(["O", "C", "O"], [1.16, 1.16]),
    "OCS": on_a_line(["O", "C", "S"], [1.16, 1.56]),
    "IC2I (I-C≡C-I)": on_a_line(["I", "C", "C", "I"], [1.99, 1.21, 1.99]),
    "C8H2 (polyyne)": polyyne(4),
    "C40H2 (polyyne)": polyyne(20),
    "C80H2 (polyyne)": polyyne(40),
}
NON_LINEAR = {
    "HN3": planar_chain(["H", "N", "N", "N"], [1.015, 1.243, 1.134], [108.8, 171.3]),
    "HNCO": planar_chain(["H", "N", "C", "O"], [0.995, 1.214, 1.166], [123.9, 172.6]),
    "H2C3 (H2C=C=C:)": cumulene_carbene(3),
    "H2C6": cumulene_carbene(6),
    "H2C20": cumulene_carbene(20),
    "H2C40": cumulene_carbene(40),
    "H2C80": cumulene_carbene(80),
    "H3C-(C≡C)20-CH3": dimethyl_polyyne(20),
    "n-C20H42": alkane(20),
    "n-C40H82": alkane(40),
    "n-C80H162": alkane(80),
    "polyoxymethylene helix, 52 units": polyoxymethylene_helix(52),
    "CO2 bent to 175 degrees": bent_co2(175.0),
    "CO2 bent to 170 degrees": bent_co2(170.0),
    "CO2 bent to 160 degrees": bent_co2(160.0),
}

HEADER = ["| molecule | atoms | length [Å] | smallest moment [u Å²] | smallest moment [a.u.] | largest moment [u Å²] "
          "| smallest / largest | largest distance of an atom from the axis [Å] |", "|---|---|---|---|---|---|---|---|"]


def row(name, elements, coordinates):
    smallest, largest, distance, length = measures(elements, coordinates)
    return (f"| {name} | {len(elements)} | {length:.1f} | {smallest:.2e} | {smallest * ATOMIC_UNIT_PER_U_ANGSTROM2:.2e} "
            f"| {largest:.2e} | {smallest / largest:.1e} | {distance:.4f} |")


def main():
    lines = ["# Linear molecules with slightly wrong coordinates and thin non-linear molecules", "",
             "Written by make_table_nearly_linear_molecules.py. a.u. = electron mass x bohr², the unit of `ROT| Eigenvalues`",
             "in the CP2K output. The axis is the principal axis of the smallest moment of inertia.", "",
             "## 1. Linear molecules, every atom displaced at random", "",
             f"Largest value of {NUMBER_OF_RANDOM_DRAWS} random draws; each Cartesian coordinate of each atom is displaced",
             "by a random number between minus and plus the given displacement.", "",
             "| molecule | atoms | length [Å] | displacement [Å] | smallest moment [u Å²] | smallest moment [a.u.] "
             "| smallest / largest | largest distance of an atom from the axis [Å] |", "|---|---|---|---|---|---|---|---|"]
    for name, (elements, r) in LINEAR.items():
        _, _, _, length = measures(elements, r)
        for displacement in DISPLACEMENTS:
            rng = np.random.default_rng(12345)
            draws = [measures(elements, r + rng.uniform(-displacement, displacement, r.shape))
                     for _ in range(NUMBER_OF_RANDOM_DRAWS)]
            smallest = max(d[0] for d in draws)
            ratio = max(d[0] / d[1] for d in draws)
            distance = max(d[2] for d in draws)
            lines.append(f"| {name} | {len(elements)} | {length:.1f} | {displacement} | {smallest:.2e} "
                         f"| {smallest * ATOMIC_UNIT_PER_U_ANGSTROM2:.2e} | {ratio:.1e} | {distance:.4f} |")
    lines += ["", "## 2. Thin non-linear molecules (built from standard bond lengths and angles)", ""] + HEADER
    for name, (elements, r) in NON_LINEAR.items():
        lines.append(row(name, elements, r))
    lines += ["", "## 3. Geometries of the test set", ""] + HEADER
    for name, (atoms, kind, _, _, _) in CASES.items():
        if len(atoms) == 1:
            continue
        elements, coordinates = read_geometry(os.path.join(HERE, "cases", name), atoms)
        lines.append(row(f"{name} ({kind})", elements, coordinates))
    lines.append("")
    with open(os.path.join(HERE, "table_nearly_linear_molecules.md"), "w") as f:
        f.write("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
