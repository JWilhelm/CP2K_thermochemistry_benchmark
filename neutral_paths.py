#!/usr/bin/env python3
"""Replace the account name and the folders of the cluster in the CP2K outputs and regtest logs of this repository by
`user` and `/scratch/...`. CP2K breaks long paths over several lines; these continuation lines are removed.
Usage: neutral_paths.py <account name> <start of the folder paths>; lists the files that still hold one of them."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ACCOUNT, FOLDER = sys.argv[1], sys.argv[2]
PATH_VALUE = {"CP2K| Program compiled in": "/scratch/.../build", "CP2K| Program executable": "/scratch/.../build/bin/cp2k.psmp",
              "CP2K| Data directory path": "/scratch/.../data"}


def replaced(lines):
    out, skip_continuation = [], None
    for line in lines:
        if skip_continuation and re.match(skip_continuation, line):
            continue
        skip_continuation = None
        match = re.match(r"(.*PROGRAM (?:STARTED|RAN) BY) +\S+$", line)
        if match:
            line = match.group(1) + "user".rjust(80 - len(match.group(1)))
        match = re.match(r"(.*PROGRAM (?:STARTED|STOPPED) IN) +\S+$", line)
        if match:
            line = match.group(1) + " /scratch/..."
            skip_continuation = r" {40,}\S+$"
        for key, value in PATH_VALUE.items():
            if line.startswith(" " + key):
                line = f" {key}".ljust(30) + value
                skip_continuation = r" CP2K\| {20,}\S+$"
        if line.startswith("submitted by "):
            line = "submitted by user"
        if line.startswith("processed in "):
            line = "processed in /scratch/..."
        # regtest logs: keep the folder of the test run, or the last folder of any other path
        line = re.sub(re.escape(FOLDER) + r"\S*/(TEST-\S*)", r"/scratch/.../\1", line)
        line = re.sub(re.escape(FOLDER) + r"\S*/(\w+)$", r"/scratch/.../\1", line)
        out.append(line)
    return out


def main():
    changed = 0
    for root, _, files in os.walk(HERE):
        if ".git" in root.split(os.sep):
            continue
        for name in files:
            if not name.endswith((".out", ".cif", ".log")):
                continue
            path = os.path.join(root, name)
            lines = open(path, errors="replace").read().split("\n")
            new = replaced(lines)
            if new != lines:
                with open(path, "w") as f:
                    f.write("\n".join(new))
                changed += 1
    left = []
    for root, _, files in os.walk(HERE):
        if ".git" in root.split(os.sep):
            continue
        for name in files:
            text = open(os.path.join(root, name), errors="replace").read()
            if ACCOUNT in text or FOLDER in text:
                left.append(os.path.relpath(os.path.join(root, name), HERE))
    print(f"{changed} files changed; files that still hold the account name or the folder: {len(left)}")
    for path in left[:20]:
        print("  ", path)


if __name__ == "__main__":
    main()
