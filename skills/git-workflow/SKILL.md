---
name: git-workflow
description: Keep git history clean and work safe, with small commits that each do one thing, clear commit messages (Conventional Commits where the project uses them), short lived branches, pull requests that are easy to review, and safe ways to split a messy working tree, resolve merge conflicts, undo a mistake or recover lost work without destroying anything. Use when asked to commit, write a commit message, create a branch or a pull request, write a PR description, rebase or merge, fix a merge conflict, undo or revert a commit, clean up history, or recover work after a bad reset.
metadata:
  version: 1.0.0
---

# Git workflow

History is a tool. Small, honest commits make review quick, make bugs easy to trace and make any mistake cheap to undo. This skill keeps commits that way and gets you out of the common git tangles without losing work.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) works. Commit after every working step, because a session or a power cut can end at any moment.

## Before you start (restate in three lines)
1. What you are about to do in git and why.
2. The state now. Branch, uncommitted changes, whether it has been pushed.
3. The project's own rules. Branch names, message style, who may push or merge.

Run `git status` and `git log --oneline -10` before anything else. Decide from what is there, not from memory.

## Commits
| Rule | Why |
|---|---|
| One purpose per commit | A commit can then be reverted or reviewed by itself |
| Commit after every working step | Nothing is lost when a session ends |
| The app works at each commit | Any commit can be checked out and searched for a bug |
| Stage files by name | Stops stray files, secrets and unrelated edits riding along |
| Formatting separate from behaviour | A reviewer can see what really changed |

**Message shape.** A first line under about 70 characters that says what changed for the user or the system, in the imperative. A blank line. Then why, and anything a reviewer would not guess. If the project uses type prefixes such as `feat` and `fix`, follow them, since release tools read them.

## Branches and pull requests
- Branch from the current main line. Keep a branch alive for days, not weeks.
- One topic per branch. A fix found on the way gets its own branch.
- Update from the main line often so conflicts stay small.
- A pull request under about 400 changed lines gets a real review. Split larger ones.
- The description says what changed, why, how it was tested, what to look at closely, and includes a screenshot for anything visible.
- Review your own diff first. Most problems are visible to the author on a second read.

## Getting out of trouble
| Situation | Safe move |
|---|---|
| Mixed changes in the working tree | Stage hunks with `git add -p` and commit each topic separately |
| Need to switch task mid change | Commit as work in progress on the branch, or `git stash` with a message |
| Wrong message on the last commit, not pushed | `git commit --amend` |
| Bad commit already pushed and shared | `git revert` it. Do not rewrite shared history |
| Merge conflict | Read both sides, decide what the code should do, edit, run the tests, then continue. Never pick a side blindly |
| Committed to the wrong branch | Create the right branch at this commit, then move the old branch back |
| Lost commits after a reset or rebase | `git reflog` shows where the branch was. Make a branch at that entry |
| Secret committed | Rotate the secret first. Removing it from history comes second and does not make it safe |
| Not sure what a command will do | Make a backup branch first with `git branch backup-before-x` |

## Rules that matter
- Never force push a branch other people use. On your own branch use `--force-with-lease`.
- Never run `git reset --hard`, `git clean` or `git checkout .` on uncommitted work without saving it first. A backup branch or a stash costs nothing.
- Never commit secrets, settings files with real values, or customer data. Check the staged list before every commit.
- Never skip hooks or signing to get a commit through. Fix what the hook found.
- Push, merge to the main line and tag only when the owner or the project rules say so.
- Do not rebase or squash someone else's commits without asking.

## Output format
1. The state found.
2. What you did, command by command, in plain words.
3. The commits made, each with its first line.
4. Anything left uncommitted or unpushed and why.
5. For a pull request, the title and the full description.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`thin-slice-build` produces the steps worth committing. `pull-request-review` reads the result. `release-checklist` turns commits into a version and a changelog.

## Limits
Say whether you pushed anything. Say when you could not see the remote or the project's branch rules and worked from the local state alone.
