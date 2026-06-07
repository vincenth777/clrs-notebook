#!/usr/bin/env python3
"""Tiny CLI to drive the CLRS notebook like a problem set.

Usage:
    ./study.py list                 # list every algorithm folder
    ./study.py next                 # show the next unsolved algorithm
    ./study.py test <query>         # run the tests for a folder (substring match)
    ./study.py check <query>        # run the tests against the reference solution
    ./study.py reveal <query>       # print the reference solution
    ./study.py progress             # show how many algorithms pass

<query> is matched as a case-insensitive substring against folder paths, e.g.
``./study.py test dijkstra`` or ``./study.py test part6/09``.
"""

from __future__ import annotations

import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PARTS = [
    "part1_foundations",
    "part2_sorting",
    "part3_data_structures",
    "part4_advanced_design",
    "part5_advanced_data_structures",
    "part6_graphs",
    "part7_selected_topics",
]


def algorithm_dirs():
    dirs = []
    for part in PARTS:
        part_dir = os.path.join(ROOT, part)
        if not os.path.isdir(part_dir):
            continue
        for name in sorted(os.listdir(part_dir)):
            folder = os.path.join(part_dir, name)
            if os.path.isdir(folder) and any(
                f.startswith("test_") for f in os.listdir(folder)
            ):
                dirs.append(folder)
    return dirs


def rel(path):
    return os.path.relpath(path, ROOT)


def match(query):
    q = query.lower().replace("\\", "/")
    hits = [d for d in algorithm_dirs() if q in rel(d).lower().replace("\\", "/")]
    if not hits:
        sys.exit("No algorithm folder matches %r" % query)
    if len(hits) > 1:
        print("Multiple matches, be more specific:")
        for h in hits:
            print("  " + rel(h))
        sys.exit(1)
    return hits[0]


def run_pytest(folder, use_reference=False):
    env = dict(os.environ)
    if use_reference:
        env["CLRS_TARGET"] = "reference"
    return subprocess.call([sys.executable, "-m", "pytest", folder], env=env)


def folder_passes(folder, use_reference=False):
    env = dict(os.environ)
    if use_reference:
        env["CLRS_TARGET"] = "reference"
    result = subprocess.run(
        [sys.executable, "-m", "pytest", folder, "-q"],
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return result.returncode == 0


def main(argv):
    if not argv:
        print(__doc__)
        return 0

    cmd = argv[0]

    if cmd == "list":
        for d in algorithm_dirs():
            print(rel(d))
        return 0

    if cmd == "progress":
        dirs = algorithm_dirs()
        done = 0
        for d in dirs:
            ok = folder_passes(d)
            done += ok
            print(("[x] " if ok else "[ ] ") + rel(d))
        print("\n%d / %d solved" % (done, len(dirs)))
        return 0

    if cmd == "next":
        for d in algorithm_dirs():
            if not folder_passes(d):
                print("Next up: " + rel(d))
                readme = os.path.join(d, "README.md")
                if os.path.exists(readme):
                    print("  open " + rel(readme))
                return 0
        print("Everything passes. ")
        return 0

    if cmd in {"test", "check", "reveal"}:
        if len(argv) < 2:
            sys.exit("usage: ./study.py %s <query>" % cmd)
        folder = match(argv[1])
        if cmd == "test":
            return run_pytest(folder, use_reference=False)
        if cmd == "check":
            return run_pytest(folder, use_reference=True)
        if cmd == "reveal":
            ref = os.path.join(folder, "solution_reference.py")
            if not os.path.exists(ref):
                sys.exit("No reference solution in " + rel(folder))
            with open(ref) as fh:
                sys.stdout.write(fh.read())
            return 0

    sys.exit("Unknown command %r (try: list, next, test, check, reveal, progress)" % cmd)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
