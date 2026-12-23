#!/usr/bin/env python3
"""Suggest the next version number and draft the changelog from git history.

Python standard library and git only, nothing to install.

Usage:
    python next_version.py                     # this folder, since the last tag
    python next_version.py --repo path/to/repo
    python next_version.py --current 1.4.2     # when there is no tag yet
    python next_version.py --since v1.4.0      # count from another point

It reads commit messages. It never tags, commits or pushes anything.
"""
import argparse
import datetime
import re
import subprocess
import sys

CONV = re.compile(r"^(?P<type>[a-zA-Z]+)(\((?P<scope>[^)]+)\))?(?P<bang>!)?:\s*(?P<text>.+)$")
FEATURE_WORDS = ("add", "added", "adds", "new", "introduce", "introduces", "support", "supports", "allow", "allows")
FIX_WORDS = ("fix", "fixed", "fixes", "repair", "repairs", "correct", "corrects", "patch", "hotfix", "resolve", "resolves")


def git(repo, *args):
    out = subprocess.run(["git", "-C", repo] + list(args), capture_output=True, text=True, encoding="utf-8", errors="replace")
    return out.returncode, out.stdout.strip()


def parse_version(text):
    m = re.search(r"(\d+)\.(\d+)\.(\d+)", text or "")
    return tuple(int(x) for x in m.groups()) if m else None


def classify(subject, body):
    """Returns (kind, text, guessed). kind is breaking, feature, fix or other."""
    m = CONV.match(subject)
    breaking = "BREAKING CHANGE" in body or "BREAKING-CHANGE" in body
    if m:
        kind = m.group("type").lower()
        text = m.group("text")
        if m.group("bang") or breaking:
            return "breaking", text, False
        if kind == "feat":
            return "feature", text, False
        if kind in ("fix", "perf", "revert"):
            return "fix", text, False
        return "other", text, False
    if breaking:
        return "breaking", subject, False
    first = re.split(r"[\s:,]", subject.strip(), maxsplit=1)[0].lower()
    if first in FEATURE_WORDS:
        return "feature", subject, True
    if first in FIX_WORDS:
        return "fix", subject, True
    return "other", subject, True


def main():
    ap = argparse.ArgumentParser(description="Suggest the next version and draft the changelog from git commits.")
    ap.add_argument("--repo", default=".", help="Path to the git repository (default this folder)")
    ap.add_argument("--current", help="Current version when no tag exists, for example 1.4.2")
    ap.add_argument("--since", help="Count commits after this tag or commit instead of the last tag")
    args = ap.parse_args()

    code, _ = git(args.repo, "rev-parse", "--git-dir")
    if code != 0:
        print("Not a git repository. Run this inside a project or pass --repo.")
        return 2

    since = args.since
    if not since:
        code, tag = git(args.repo, "describe", "--tags", "--abbrev=0")
        since = tag if code == 0 and tag else None
    current = parse_version(args.current) or parse_version(since) or (0, 0, 0)
    if args.current and not parse_version(args.current):
        print("Could not read a version from --current. Use three numbers such as 1.4.2")
        return 2

    rng = [since + "..HEAD"] if since else []
    code, raw = git(args.repo, "log", "--no-merges", "--pretty=format:%h%x1f%s%x1f%b%x1e", *rng)
    if code != 0:
        print("Could not read the history after " + str(since))
        return 2
    groups = {"breaking": [], "feature": [], "fix": [], "other": []}
    guessed = 0
    for rec in raw.split("\x1e"):
        rec = rec.strip("\n")
        if not rec.strip():
            continue
        fields = rec.split("\x1f")
        short, subject = fields[0].strip(), fields[1].strip()
        body = fields[2] if len(fields) > 2 else ""
        kind, text, was_guess = classify(subject, body)
        guessed += 1 if was_guess else 0
        groups[kind].append((short, text))
    total = sum(len(v) for v in groups.values())

    major, minor, patch = current
    if total == 0:
        nxt, reason = None, "No commits since the last release, so there is nothing to ship."
    elif groups["breaking"]:
        if major == 0:
            nxt, reason = (0, minor + 1, 0), "Breaking change before 1.0, so the middle number goes up."
        else:
            nxt, reason = (major + 1, 0, 0), "Breaking change, so the first number goes up."
    elif groups["feature"]:
        nxt, reason = (major, minor + 1, 0), "New features and nothing breaking, so the middle number goes up."
    else:
        nxt, reason = (major, minor, patch + 1), "Fixes and upkeep only, so the last number goes up."

    print("Last release        %s" % (since or "none found, counting the whole history"))
    print("Current version     %d.%d.%d" % current)
    print("Commits since then  %d" % total)
    print("Breaking changes    %d" % len(groups["breaking"]))
    print("New features        %d" % len(groups["feature"]))
    print("Fixes               %d" % len(groups["fix"]))
    print("Other changes       %d" % len(groups["other"]))
    if guessed:
        print("Guessed from words  %d commits do not use the type prefix (feat, fix and so on), so check them by hand" % guessed)
    if nxt is None:
        print("Suggested version   none")
        print("Why                 " + reason)
        return 0
    version = "%d.%d.%d" % nxt
    print("Suggested version   " + version)
    print("Why                 " + reason)
    print("")
    print("Draft changelog entry. Rewrite each line for the people who use the product.")
    print("")
    print("## [%s] - %s" % (version, datetime.date.today().isoformat()))
    for key, head in (("breaking", "Breaking"), ("feature", "Added"), ("fix", "Fixed"), ("other", "Changed")):
        if groups[key]:
            print("")
            print("### " + head)
            for short, text in groups[key]:
                print("- %s (%s)" % (text[:1].upper() + text[1:], short))
    return 0


if __name__ == "__main__":
    sys.exit(main())
