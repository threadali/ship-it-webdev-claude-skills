"""Test that each skill description picks up the right requests. Standard library only.

Every skill has evals/triggers.json with 5 phrases that should load it and 3 near
misses that should go elsewhere (to the skill named in goes_to, or "none" when the
request belongs to no skill in this pack).

  python scripts/check_triggers.py            check the files are complete and consistent
  python scripts/check_triggers.py --prompt   print one routing prompt to give to a model
  python scripts/check_triggers.py --score answers.json
                                              score the model's reply, a JSON object that
                                              maps each phrase number to a skill name or "none"

The routing prompt holds only what Claude sees when it chooses a skill: the names and
the descriptions. So a wrong pick points at a description, not at the skill body.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load():
    skills, cases, problems = {}, [], []
    for folder in sorted((ROOT / "skills").iterdir()):
        if not (folder / "SKILL.md").is_file():
            continue
        text = (folder / "SKILL.md").read_text(encoding="utf-8")
        m = re.search(r"^description:\s*(.+)$", text, re.M)
        skills[folder.name] = m.group(1).strip() if m else ""
    for name in skills:
        path = ROOT / "skills" / name / "evals" / "triggers.json"
        if not path.is_file():
            problems.append("%s has no evals/triggers.json" % name)
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        yes, no = data.get("should_trigger", []), data.get("should_not_trigger", [])
        if data.get("skill_name") != name:
            problems.append("%s triggers.json has the wrong skill_name" % name)
        if len(yes) < 5:
            problems.append("%s has %d phrases that should trigger, 5 are needed" % (name, len(yes)))
        if len(no) < 3:
            problems.append("%s has %d phrases that should not trigger, 3 are needed" % (name, len(no)))
        for phrase in yes:
            cases.append({"phrase": phrase, "want": name, "kind": "should", "skill": name})
        for item in no:
            goes = item.get("goes_to", "none")
            if goes == name or (goes != "none" and goes not in skills):
                problems.append("%s sends '%s' to %s, which is not another skill here" % (name, item.get("phrase"), goes))
            cases.append({"phrase": item.get("phrase", ""), "want": goes, "kind": "should not", "skill": name})
    seen = {}
    for c in cases:
        key = c["phrase"].lower()
        if key in seen and seen[key] != c["want"]:
            problems.append("'%s' is expected to go to both %s and %s" % (c["phrase"], seen[key], c["want"]))
        seen[key] = c["want"]
    for i, c in enumerate(cases, 1):
        c["id"] = str(i)
    return skills, cases, problems


def prompt(skills, cases):
    out = ["You are choosing which skill to load for a user request. Below are the available skills,",
           "each with its name and description. For every numbered request, pick the one skill whose",
           "description fits best, or \"none\" if no skill here fits. Judge only from the descriptions.",
           "Reply with one JSON object that maps each request number to a skill name or \"none\".",
           "No other text.", "", "SKILLS"]
    for name, desc in skills.items():
        out.append("- %s: %s" % (name, desc))
    out += ["", "REQUESTS"]
    for c in cases:
        out.append("%s. %s" % (c["id"], c["phrase"]))
    return "\n".join(out)


def score(skills, cases, answers):
    wrong = []
    per = {}
    for c in cases:
        got = str(answers.get(c["id"], "missing")).strip()
        if got != "missing" and got not in skills:
            got = "none"  # a skill from another pack means no skill here
        ok = got == c["want"]
        row = per.setdefault(c["skill"], [0, 0])
        row[0] += ok
        row[1] += 1
        if not ok:
            wrong.append(c | {"got": got})
    for name, (ok, total) in sorted(per.items()):
        print("%-26s %d of %d" % (name, ok, total))
    for c in wrong:
        print("WRONG  [%s, %s trigger] '%s' went to %s, expected %s" % (c["skill"], c["kind"], c["phrase"], c["got"], c["want"]))
    print("%d of %d phrases routed as expected" % (len(cases) - len(wrong), len(cases)))
    return 1 if wrong else 0


def main(argv):
    skills, cases, problems = load()
    if "--prompt" in argv:
        print(prompt(skills, cases))
        return 0
    if "--score" in argv:
        raw = Path(argv[argv.index("--score") + 1]).read_text(encoding="utf-8")
        m = re.search(r"\{.*\}", raw, re.S)
        return score(skills, cases, json.loads(m.group(0)))
    for p in problems:
        print("FAIL ", p)
    print("%d skills, %d phrases, %d problems" % (len(skills), len(cases), len(problems)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
