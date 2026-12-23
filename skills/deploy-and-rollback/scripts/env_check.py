#!/usr/bin/env python3
"""Compare the settings a project expects with the settings an environment has.

Python standard library only, nothing to install.
It prints the NAMES of settings only. It never prints a value.

Usage:
    python env_check.py --example .env.example --env .env
    python env_check.py --example .env.example --env production.env --git

--git also checks that the real settings file is not tracked by git.
Exit code 0 when nothing is missing, 1 when a required setting is missing
or the secrets file is tracked, 2 when a file cannot be read.
"""
import argparse
import os
import re
import subprocess
import sys

LINE = re.compile(r"^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)$")


def read_keys(path):
    """Returns (keys in order, set of keys with an empty value, duplicated keys)."""
    keys, empty, dupes = [], set(), []
    with open(path, encoding="utf-8", errors="replace") as fh:
        for raw in fh:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            m = LINE.match(line)
            if not m:
                continue
            key, value = m.group(1), m.group(2).strip()
            value = value.split(" #")[0].strip().strip("'\"")
            if key in keys:
                dupes.append(key)
            else:
                keys.append(key)
            if value == "":
                empty.add(key)
            else:
                empty.discard(key)
    return keys, empty, dupes


def main():
    ap = argparse.ArgumentParser(description="Compare expected settings with real ones. Prints names only, never values.")
    ap.add_argument("--example", required=True, help="The template that lists every setting, for example .env.example")
    ap.add_argument("--env", required=True, help="The real settings file for the environment you are about to deploy")
    ap.add_argument("--git", action="store_true", help="Also fail when the real settings file is tracked by git")
    args = ap.parse_args()

    for path in (args.example, args.env):
        if not os.path.isfile(path):
            print("Cannot find " + path)
            return 2
    want, want_empty, _ = read_keys(args.example)
    have, have_empty, dupes = read_keys(args.env)
    missing = [k for k in want if k not in have]
    blank = [k for k in want if k in have and k in have_empty and k not in want_empty]
    extra = [k for k in have if k not in want]
    fail = False

    print("Expected settings   %d in %s" % (len(want), os.path.basename(args.example)))
    print("Settings found      %d in %s" % (len(have), os.path.basename(args.env)))
    if missing:
        fail = True
        print("FAIL  Missing       " + ", ".join(missing))
    else:
        print("PASS  Missing       Every expected setting is present")
    if blank:
        print("WARN  Empty         " + ", ".join(blank))
    else:
        print("PASS  Empty         No expected setting is left empty")
    if extra:
        print("WARN  Not in the template  " + ", ".join(extra) + ". Add them to the template or remove them")
    else:
        print("PASS  Not in the template  Nothing extra")
    if dupes:
        print("WARN  Set twice     " + ", ".join(sorted(set(dupes))) + ". The last one wins")
    if args.git:
        folder = os.path.dirname(os.path.abspath(args.env))
        out = subprocess.run(["git", "-C", folder, "ls-files", "--error-unmatch", os.path.basename(args.env)],
                             capture_output=True, text=True)
        if out.returncode == 0:
            fail = True
            print("FAIL  Git           The real settings file is tracked by git. Remove it from git and rotate every secret in it")
        else:
            print("PASS  Git           The real settings file is not tracked by git")
    print("Verdict  " + ("Not ready. Fix the FAIL lines before you deploy." if fail else "Settings line up. Values were not read or checked."))
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
