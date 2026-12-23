---
name: release-checklist
description: Turn merged work into a safe release, with a version number worked out from the changes (semantic versioning), a changelog and release notes written for the people who use the product, a go or no go check, a rollback plan and the announcement. Includes a small script that reads git history, suggests the next version and drafts the changelog. Use when asked to cut or prepare a release, bump the version, decide between major, minor and patch, write a changelog or release notes, tag a release, plan a hotfix, or check whether a build is ready to ship.
metadata:
  version: 1.0.0
---

# Release checklist

A release is a promise that this exact set of changes is safe to run. This skill makes the promise checkable. Every release gets a version that means something, notes people can read and a way back.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) ships updates to its own web apps and to client sites.

## Before you start (restate in four lines)
1. What is going out. The commits or pull requests since the last release.
2. Who feels it. End users, API clients, the client's staff, other developers.
3. How this project releases. On merge, on a schedule, by hand.
4. The last release and whether it went well.

## The method
1. **List what changed.** Run the script below or read the log since the last tag.
2. **Sort each change** as breaking, new, fix or internal. Read the diff for anything the message does not make clear.
3. **Pick the version** with the table below.
4. **Write the changelog entry** for readers, not for developers. What they can now do, what was fixed, what they must change.
5. **Run the go or no go check.**
6. **Write the rollback plan** before releasing, not during the incident.
7. **Stop for approval.** Tagging, publishing and announcing happen only on a yes.
8. **After release**, watch the first hour and record what happened.

## The version script
```
python scripts/next_version.py
python scripts/next_version.py --repo path/to/project --current 1.4.2
```
It reads commit messages since the last tag, counts breaking changes, features and fixes, suggests the next version and prints a draft changelog entry. It uses the Python standard library and git. It never tags, commits or pushes. Commits that do not use a type prefix are guessed from their first word and flagged for a hand check.

## Which number goes up
| Change | Version | Example |
|---|---|---|
| Something existing callers rely on was removed or changed | Major (2.0.0) | A field renamed in an API reply, a setting removed |
| Something new that breaks nothing | Minor (1.5.0) | A new page, endpoint or option |
| A fix or internal change only | Patch (1.4.3) | A bug fix, a speed up, a dependency update |
| Before 1.0.0 | Breaking changes raise the middle number | 0.4.0 to 0.5.0 |

For a client website with no outside callers, a date based version such as 2026.03.1 is simpler and just as honest.

## Go or no go
| Check | Go when |
|---|---|
| Tests and build | Green on the exact commit being released |
| Tried by a person | The main flow and each changed feature were used on a staging copy |
| Migrations | Rehearsed, reversible or backed up, and ordered with the code |
| Settings | Every new setting exists in the target environment |
| Rollback | Written, and the previous version is still available |
| Breaking changes | Announced, with a migration note |
| Timing | Not late on a Friday, not during the client's peak hours, someone is around for the next hour |
| Open must fix bugs | None |

One no means no. Say which line failed.

## Writing the notes
- Lead with what the reader gains. "You can now export orders as CSV".
- Group as Added, Changed, Fixed, Removed, Security.
- One line per change, in plain words, no ticket numbers alone, no internal names.
- Breaking changes go first with what to do about them.
- Leave out refactors and chores that no user can notice.
- Thank contributors by name when the project is public.

## Hotfixes
Branch from the released version, not from the main line. Make the smallest fix. Run the same checks. Release as a patch. Bring the fix back to the main line the same day.

## Rules that matter
- Never release a commit that was not the one tested.
- Never reuse or move a version tag.
- Never release a breaking change as a minor or patch version.
- Tag, publish and announce only after the owner says yes.
- If a check could not be run, the answer is no go until someone accepts the risk by name.

## Output format
1. The suggested version and the reason.
2. The changelog entry.
3. Release notes for users, shorter and friendlier than the changelog.
4. The go or no go table, filled in.
5. The rollback plan.
6. What needs approval.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`git-workflow` for commit messages the script can read. `deploy-and-rollback` to put the release live. `verify-before-done` on the release candidate. `production-incident` if it goes wrong.

## Limits
Say whether the script ran or the log was read by hand, which checks you ran yourself and which you took from someone's word, and that the version is a suggestion until a person confirms it.
