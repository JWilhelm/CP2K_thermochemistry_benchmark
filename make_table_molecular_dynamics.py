#!/usr/bin/env python3
"""Compare the short molecular dynamics runs of two builds: number of degrees of freedom, temperature, and whether the
file with the energies of all steps is identical to all digits. Writes table_molecular_dynamics.md."""
import os
import re
from make_inputs import MD_CASES

HERE = os.path.dirname(os.path.abspath(__file__))
LABELS = ("current_master", "pull_request")
TITLE = {"current_master": "current CP2K master", "pull_request": "pull request"}


def read_run(folder, label):
    output = open(os.path.join(folder, f"md_{label}.out"), errors="replace").read()
    energies = open(os.path.join(folder, f"md_{label}.ener")).read()
    steps = [line.split() for line in energies.splitlines() if not line.startswith("#")]
    return {"ended": "PROGRAM ENDED" in output,
            "invariants": int(re.search(r"DOF\| Invariants \(translations \+ rotations\)\s+(\d+)", output).group(1)),
            "degrees_of_freedom": int(re.search(r"DOF\| Degrees of freedom\s+(\d+)", output).group(1)),
            "temperature_first": float(steps[0][3]), "temperature_last": float(steps[-1][3]),
            "energies": [step[:-1] for step in steps]}  # the last column is the run time of the step


def main():
    lines = ["# Short molecular dynamics runs (10 steps, GFN1-xTB)", "",
             "Written by make_table_molecular_dynamics.py. Invariants = translations and rotations that CP2K takes out",
             "of the number of degrees of freedom. 'identical' = time, kinetic energy, temperature, potential energy",
             "and conserved quantity of all steps (file md-1.ener) are the same to all printed digits in both builds.", "",
             "| case | atoms | cell | " + " | ".join(
                 f"{TITLE[l]}: invariants / degrees of freedom / T at step 0 and 10 [K]" for l in LABELS) + " | identical |",
             "|---|---|---|---|---|---|"]
    for name, (atoms, _, cell) in MD_CASES.items():
        folder = os.path.join(HERE, "cases_molecular_dynamics", name)
        runs = [read_run(folder, label) for label in LABELS]
        cells = [name, str(len(atoms)), "periodic" if cell else "not periodic"]
        for run in runs:
            assert run["ended"], name
            cells.append(f"{run['invariants']} / {run['degrees_of_freedom']} / {run['temperature_first']:.3f}, "
                         f"{run['temperature_last']:.3f}")
        cells.append("yes" if runs[0]["energies"] == runs[1]["energies"] else "no")
        lines.append("| " + " | ".join(cells) + " |")
    lines.append("")
    with open(os.path.join(HERE, "table_molecular_dynamics.md"), "w") as f:
        f.write("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
