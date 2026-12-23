"""Read GitHub Actions workflow files and report common faults. Standard library only.

Usage:
  python workflow_check.py                      checks .github/workflows/*.yml and *.yaml
  python workflow_check.py path/to/ci.yml ...   checks the files you name
  python workflow_check.py --json               prints the findings as JSON

It reads text only and runs nothing. Exit code 1 means at least one FAIL.
"""
import glob
import json
import re
import sys

UNTRUSTED = (
    r"github\.event\.(pull_request\.(title|body|head\.ref|head\.label)|issue\.(title|body)"
    r"|comment\.body|review\.body|head_commit\.message|commits)|github\.head_ref"
)


def indent(line):
    return len(line) - len(line.lstrip(" "))


def jobs_of(lines):
    """Return {job name: [(line number, text), ...]} for the jobs block."""
    jobs, name, base, inside = {}, None, None, False
    for no, line in enumerate(lines, 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if re.match(r"^jobs:\s*$", line):
            inside = True
            continue
        if inside and indent(line) == 0:
            inside = False
        if not inside:
            continue
        if base is None:
            base = indent(line)
        m = re.match(r"^\s*([A-Za-z0-9_-]+):\s*$", line)
        if indent(line) == base and m:
            name = m.group(1)
            jobs[name] = []
        elif name:
            jobs[name].append((no, line))
    return jobs


def run_lines(lines):
    """Yield (line number, text) for every line that belongs to a run command."""
    block = None
    for no, line in enumerate(lines, 1):
        if block is not None:
            if line.strip() and indent(line) <= block:
                block = None
            else:
                yield no, line
                continue
        m = re.match(r"^(\s*)(- )?run:\s*(.*)$", line)
        if m:
            rest = m.group(3).strip()
            if rest in ("|", ">", "|-", ">-", "|+", ">+"):
                block = len(m.group(1)) + (2 if m.group(2) else 0)
            else:
                yield no, rest


def check(path):
    out = []

    def add(level, line, text):
        out.append({"file": path.replace("\\", "/"), "level": level, "line": line, "finding": text})

    with open(path, encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    text = "\n".join(l for l in lines if not l.lstrip().startswith("#"))

    for no, body in run_lines(lines):
        if re.search(r"\$\{\{\s*secrets\.", body):
            add("FAIL", no, "a secret is written into a run line. Pass it through env on that step")
        if re.search(r"\$\{\{[^}]*(" + UNTRUSTED + r")", body):
            add("FAIL", no, "untrusted event text is used inside a run line. Pass it through env")
        if re.search(r"\bnpm (install|i)\s*$", body.strip()):
            add("WARN", no, "plain npm install. Use npm ci so the lockfile decides the versions")

    if re.search(r"^\s*pull_request_target\b|\[[^\]]*pull_request_target", text, re.M):
        if re.search(r"ref:\s*\$\{\{\s*github\.event\.pull_request\.head\.(sha|ref)|ref:\s*\$\{\{\s*github\.head_ref", text):
            add("FAIL", 0, "pull_request_target with a checkout of the pull request head runs untrusted code with secrets")
        else:
            add("WARN", 0, "pull_request_target is used. Make sure no step checks out or runs the fork's code")

    top_perms = bool(re.search(r"^permissions:", text, re.M))
    if re.search(r"^permissions:\s*write-all", text, re.M):
        add("WARN", 0, "permissions is write-all. Start from contents: read and widen per job")

    jobs = jobs_of(lines)
    if not jobs:
        add("WARN", 0, "no jobs found. Is this a workflow file")
    for name, body in jobs.items():
        joined = "\n".join(t for _, t in body)
        if re.search(r"^\s*uses:\s*\S+/\.github/workflows/", joined, re.M) and "steps:" not in joined:
            continue  # a job that calls a reusable workflow has no steps of its own
        if not re.search(r"^\s*timeout-minutes:", joined, re.M):
            add("WARN", body[0][0] - 1 if body else 0, "job '%s' has no timeout-minutes" % name)
        if not top_perms and not re.search(r"^\s*permissions:", joined, re.M):
            add("WARN", body[0][0] - 1 if body else 0, "job '%s' runs with the default token rights. Add a permissions block" % name)

    for no, line in enumerate(lines, 1):
        if line.lstrip().startswith("#"):
            continue
        m = re.match(r"^\s*(- )?uses:\s*([^\s#]+)", line)
        if m:
            ref = m.group(2).strip("'\"")
            if ref.startswith(("./", "docker://")):
                continue
            if "@" not in ref:
                add("WARN", no, "action %s has no version" % ref)
            elif ref.split("@", 1)[1] in ("main", "master", "latest", "develop", "dev"):
                add("WARN", no, "action %s follows a moving branch. Pin a version or a commit" % ref)
        if re.match(r"^\s*continue-on-error:\s*true", line):
            add("WARN", no, "continue-on-error lets a failing step pass")

    if re.search(r"\b(pull_request|push)\b", text) and not re.search(r"^concurrency:|^\s+concurrency:", text, re.M):
        add("WARN", 0, "no concurrency group, so older runs on the same branch keep running")
    return out


def main(argv):
    as_json = "--json" in argv
    files = [a for a in argv if not a.startswith("--")]
    if not files:
        files = sorted(glob.glob(".github/workflows/*.yml") + glob.glob(".github/workflows/*.yaml"))
    if not files:
        print("No workflow files found. Run this in a repository root or name the files.")
        return 2
    findings = []
    for path in files:
        try:
            findings.extend(check(path))
        except (OSError, UnicodeDecodeError) as e:
            findings.append({"file": path.replace("\\", "/"), "level": "FAIL", "line": 0, "finding": "cannot be read (%s)" % e})
    seen = ""
    for path in files:
        try:
            with open(path, encoding="utf-8") as fh:
                seen += "\n".join(l for l in fh.read().split("\n") if not l.lstrip().startswith("#"))
        except (OSError, UnicodeDecodeError):
            pass
    if seen and not re.search(r"\bpull_request\b", seen):
        findings.append({"file": "all files", "level": "WARN", "line": 0,
                         "finding": "no workflow runs on pull requests, so a change is only checked after it merges"})
    fails = sum(1 for f in findings if f["level"] == "FAIL")
    warns = len(findings) - fails
    if as_json:
        print(json.dumps({"files": [p.replace("\\", "/") for p in files], "fail": fails, "warn": warns, "findings": findings}, indent=2))
    else:
        for path in files:
            mine = [f for f in findings if f["file"] == path.replace("\\", "/")]
            if not mine:
                print("PASS  %s" % path.replace("\\", "/"))
            for f in mine:
                where = "%s:%d" % (f["file"], f["line"]) if f["line"] else f["file"]
                print("%s  %s  %s" % (f["level"], where, f["finding"]))
        for f in findings:
            if f["file"] == "all files":
                print("%s  %s  %s" % (f["level"], f["file"], f["finding"]))
        print("%d files, %d fail, %d warn" % (len(files), fails, warns))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
