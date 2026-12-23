#!/usr/bin/env python3
"""Compare the vibrational frequencies, intensities, reduced masses and force constants printed by the current CP2K
master and by the pull request, as printed (all digits). Writes table_printed_frequencies.md."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PRINTED = (" VIB|Frequency", " VIB|Intensities", " VIB|Red.Masses", " VIB|Frc consts")


def printed_lines(folder, label):
    path = os.path.join(folder, f"vib_{label}.out")
    if not os.path.exists(path):
        return None
    return [line for line in open(path, errors="replace").read().splitlines() if line.startswith(PRINTED)]


def main():
    lines = ["# Printed frequencies: current CP2K master and pull request", "",
             "Written by make_table_printed_frequencies.py. Compared as printed (all digits): the lines `VIB|Frequency`,",
             "`VIB|Intensities`, `VIB|Red.Masses` and `VIB|Frc consts` of `vib_current_master.out` and `vib_pull_request.out`.", "",
             "| case | frequencies, current CP2K master | frequencies, pull request | all printed lines identical |", "|---|---|---|---|"]
    identical, compared, different = 0, 0, []
    for name in sorted(os.listdir(os.path.join(HERE, "cases"))):
        folder = os.path.join(HERE, "cases", name)
        master, pull_request = printed_lines(folder, "current_master"), printed_lines(folder, "pull_request")
        if master is None or pull_request is None:
            lines.append(f"| {name} | {'no output' if master is None else ''} | {'no output' if pull_request is None else ''} | - |")
            continue
        compared += 1
        count = [sum(len(line.split()) - 2 for line in run if line.startswith(PRINTED[0])) for run in (master, pull_request)]
        same = master == pull_request
        identical += same
        if not same:
            different.append(name)
        lines.append(f"| {name} | {count[0]} | {count[1]} | {'yes' if same else 'no'} |")
    lines += ["", f"Identical in {identical} of {compared} cases. Different: {', '.join(different) if different else 'none'}.", ""]
    with open(os.path.join(HERE, "table_printed_frequencies.md"), "w") as f:
        f.write("\n".join(lines))
    print(lines[-2])


if __name__ == "__main__":
    main()
