#!/usr/bin/env python3
"""Local approximation of the event's Lean check (the official script is private).

Builds lean/, scans our sources for sorry / native_decide / axiom, and prints the axioms each
claimed declaration depends on. Declarations come from the command line or lean/CLAIMED.txt
(one fully qualified name per line, '#' for comments).

Exit code 0 only if the build passes and every claimed declaration uses allowed axioms only.

Another Lake project can be checked the same way by setting two environment variables:
LEAN_DIR (the project directory, default lean/) and LEAN_LIB (its library name, default Mathathon),
for example  LEAN_DIR=zeta3/lean LEAN_LIB=Zeta3 python3 scripts/lean_check.py
"""
import os
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
LEAN = pathlib.Path(os.environ.get("LEAN_DIR", ROOT / "lean")).resolve()
LIB = os.environ.get("LEAN_LIB", "Mathathon")
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
ENV = dict(os.environ, PATH=f"{pathlib.Path.home()}/.elan/bin:{os.environ.get('PATH', '')}")


def run(cmd):
    return subprocess.run(cmd, cwd=LEAN, env=ENV, capture_output=True, text=True)


def axioms_of(names):
    """Run `#print axioms` for all names in one Lean process.
    Returns {name: (set of axioms, None)} or {name: (None, error text)}."""
    with tempfile.NamedTemporaryFile("w", suffix=".lean", dir=LEAN, delete=False) as t:
        t.write(f"import {LIB}\n" + "".join(f"#print axioms {n}\n" for n in names))
    try:
        res = run(["lake", "env", "lean", t.name])
    finally:
        os.unlink(t.name)
    out = res.stdout + res.stderr
    found = {}
    for m in re.finditer(r"'(\S+)' (does not depend on any axioms|depends on axioms: \[(.*?)\])", out, re.S):
        axs = set() if m.group(3) is None else {a.strip() for a in m.group(3).split(",") if a.strip()}
        found[m.group(1)] = (axs, None)
    base = os.path.basename(t.name)
    errors = {}
    for m in re.finditer(re.escape(base) + r":(\d+):\d+: error: (.*?)(?=\n\S*" + re.escape(base) + r":\d+:\d+: |\Z)", out, re.S):
        errors[int(m.group(1))] = m.group(2).strip()
    result = {}
    for k, n in enumerate(names):
        if n in found:
            result[n] = found[n]
        else:
            result[n] = (None, errors.get(k + 2, out.strip()[-400:] or "no output"))
    return result


def main():
    names = sys.argv[1:]
    claimed = LEAN / "CLAIMED.txt"
    if not names and claimed.exists():
        names = [l.strip() for l in claimed.read_text().splitlines()
                 if l.strip() and not l.lstrip().startswith("#")]

    ok = True
    print("== lake build ==")
    build = run(["lake", "build"])
    print((build.stdout + build.stderr).strip()[-2000:] or "(no output)")
    if build.returncode != 0:
        print("BUILD FAILED")
        return 1

    print(f"\n== source scan ({LEAN.name}/{LIB}) ==")
    pattern = re.compile(r"\b(sorry|native_decide|admit)\b|^\s*axiom\s")
    hits = 0
    for f in sorted([LEAN / f"{LIB}.lean", *(LEAN / LIB).rglob("*.lean")]):
        for i, line in enumerate(f.read_text().splitlines(), 1):
            code = line.split("--")[0]
            if pattern.search(code):
                hits += 1
                print(f"{f.relative_to(ROOT)}:{i}: {line.strip()}")
    print(f"{hits} occurrence(s) of sorry / native_decide / admit / axiom")

    print("\n== axioms of claimed declarations ==")
    if not names:
        print("none listed (pass names, or add them to lean/CLAIMED.txt)")
    # One Lean process for all names: importing the library once instead of once per declaration.
    results = axioms_of(names) if names else {}
    for name in names:
        used, err = results.get(name, (None, "no answer from Lean"))
        if used is None:
            # fall back to a process of its own, to get the exact error for this name
            used, err = axioms_of([name]).get(name, (None, "no answer from Lean"))
        if used is None:
            ok = False
            print(f"FAIL  {name}: {err[:400]}")
            continue
        bad = sorted(used - ALLOWED)
        if bad:
            ok = False
            print(f"FAIL  {name}: disallowed {bad}")
        else:
            print(f"OK    {name}: {sorted(used) or 'no axioms'}")

    # The statements as Lean prints them, so that a reader can compare them with a printed copy.
    if names:
        with tempfile.NamedTemporaryFile("w", suffix=".lean", dir=LEAN, delete=False) as t:
            t.write(f"import {LIB}\n" + "".join(f"#check @{n}\n" for n in names))
        try:
            res = run(["lake", "env", "lean", t.name])
        finally:
            os.unlink(t.name)
        (LEAN / "lean_statements.out").write_text(
            "Output of `#check @name` for every declaration of CLAIMED.txt, in that order.\n\n"
            + (res.stdout + res.stderr).replace(os.path.basename(t.name), "check.lean"))
        print(f"\nstatements: written to {LEAN.name}/lean_statements.out")

    print("\nRESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
