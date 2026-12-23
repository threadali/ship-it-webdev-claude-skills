---
name: project-handover
description: Hand over a website or web app so the next person can run it without you, with a readme that gets it started in minutes, an owner's test guide, a runbook for deploys, backups and common problems, a list of accounts and settings by name, the decisions made and what is still open. Use when asked to write a README, project documentation, setup instructions, a runbook, handover or handoff notes, onboarding docs or a client handover pack, when finishing a project or a branch, when a developer is leaving, or when a session must stop and someone else will pick the work up.
metadata:
  version: 1.0.0
---

# Project handover

A project is only as good as the next person's first hour with it. This skill writes the few documents that make that hour work, from the code as it really is, and tests them by following them.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) hands sites to clients and keeps its own projects resumable. Every repository keeps a short owner's test guide and a progress file that are updated with the work.

## Before you start (restate in three lines)
1. Who receives this. A client who will use it, a developer who will change it, or yourself next week.
2. What state the work is in. Finished, paused or partly built.
3. What already exists in writing and whether it is still true.

## The method
1. **Write for the reader you named.** A client needs what to click. A developer needs how to run and change it. Do not mix them in one page.
2. **Write from the code**, not from memory. Open the scripts, the config and the settings template and copy the real commands.
3. **Follow your own instructions** on a clean copy. Every step you had to guess is a missing line.
4. **Keep each document short** and give it one job, using the table below.
5. **State what is not real.** Fakes, stand ins, things that need an account or a later check.
6. **List open items** with a recommended answer for each, so nobody has to ask.
7. **Hand over access separately.** Names of accounts in the document. Passwords and keys through a password manager, never in a file.

## The documents
| Document | Reader | Holds |
|---|---|---|
| Readme | Developer | What it is, what you need installed, the one command to start it, the one command to test it, the address, the folder map |
| Owner's test guide | Client or owner | The address, the login, five things to try and what should happen for each |
| Runbook | Whoever is on call | How to deploy and roll back, where logs are, backups and how to restore, renewals and their dates, the five most likely problems with the fix for each |
| Settings and accounts | Developer | Every setting by name with what it is for, every outside account with who owns it. No values |
| Decisions | Developer | Each choice that would surprise a newcomer, with the reason and the date |
| Progress file | Next person | Done, in progress, next, known problems, the exact command to resume |
| Changelog | Everyone | What changed in each release, in plain words |

## A readme that works
1. One sentence on what this is and who it is for.
2. What must be installed, with versions.
3. Setup in numbered steps that can be pasted.
4. Start, test and build commands.
5. Where it runs. Local address, staging, production.
6. How it is laid out, one line per folder.
7. How to deploy, or a link to the runbook.
8. Who to ask.

## When work stops mid way
- Commit what works. Do not leave half finished changes uncommitted.
- Update the progress file last, when everything else is saved.
- Say what was being tried when you stopped and what you would do next.
- Note any server or job you started and whether it is still running.

## Rules that matter
- Never write a secret, a password, a token or customer data into a document.
- Every command in a document was run. If it was not, mark it as not tested.
- A document that describes a feature is updated in the same change as the feature.
- Plain words for client documents. No internal names or codes.
- Do not document what the code already says clearly. Document why, how to run it and what will surprise people.
- Out of date documents are worse than none. Remove or fix what is no longer true, and say what you removed.

## Output format
1. The list of documents written or updated, with the path of each.
2. The documents themselves.
3. What you tested by following them and what failed.
4. Stand ins and things that need a real account or a later check.
5. Open questions with the recommended answer for each.
6. For the owner, the address, the login, the one command that starts it, and what to try first.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`verify-before-done` comes just before this. `codebase-onboarding` is the same job from the receiving side. `release-checklist` for the changelog. `deploy-and-rollback` supplies the runbook steps.

## Limits
Say which instructions you followed on a clean copy and which you wrote from reading the code. Say which accounts you could not see and so could not document.
