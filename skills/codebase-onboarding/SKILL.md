---
name: codebase-onboarding
description: Get to know an unfamiliar or inherited codebase quickly and safely, mapping how it starts, how it is laid out, where the data lives, how a request travels from the screen to the database, what the tests cover and where the risks are, then writing a short map so the next change lands in the right place. Use when asked to explain this codebase, understand a legacy or inherited project, find where something is handled, take over a client's site or app, onboard a new developer, or before changing code you did not write.
metadata:
  version: 1.0.0
---

# Codebase onboarding

Changing code you do not understand is how small jobs become long ones. This skill spends a short, fixed amount of time building a map, so that the first change is made in the right file for the right reason.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) takes over websites and apps that other people built.

## Before you start (restate in three lines)
1. Why you are here. The change, the bug or the takeover.
2. What you were given. Repository, access, documents, a person to ask.
3. How long the map may take. Default one hour for a small project and half a day for a large one.

## The method
1. **Read the instructions the project wrote for itself.** The readme, contributor notes, any file written for AI assistants, the changelog. Note what they claim, then verify it.
2. **Make it run.** Find the one command that starts it and the one that runs the tests. If either fails, that is the first finding. Do not fix it yet.
3. **Read the manifests.** The dependency files, the build config, the deploy config, the list of expected settings. They show the stack, the age and the outside services in ten minutes.
4. **Map the top level.** One line per folder saying what lives there.
5. **Follow one real request end to end.** Pick the feature closest to your task. Trace it from the route or the button, through each layer, to the query and back. Write down every file touched.
6. **Find the data.** Tables or collections, who writes each one, and where migrations live.
7. **Read the history.** The last 30 commits, the files changed most often and the newest files. Busy files are where the bugs and the knowledge are.
8. **Check the safety net.** What the tests cover, whether they pass, whether anything runs them automatically.
9. **Write the map** and the risks before changing anything.

## Where to look
| Question | Look at |
|---|---|
| How does it start | Readme, package scripts, Makefile, Procfile, compose file, deploy config |
| What does it depend on | Dependency manifests and lock files, with versions and dates |
| Where do requests enter | Route files, URL config, page folders, controllers |
| Where are the rules | Service or model layer, and anything named for the business itself |
| Where is the data | Models, schema files, migrations |
| What talks to the outside | Settings names, client wrappers, webhook handlers |
| What runs on a timer | Scheduled jobs, queues, workers |
| What is fragile | Files with the most changes, the longest files, comments that say do not touch |

## Rules that matter
- Read before you run anything that writes. Never run a migration, a seed or a deploy script to see what it does.
- Never open or print secrets files. Read the template that lists the setting names.
- Follow the conventions you find, even ones you dislike. Consistency beats taste in someone else's house.
- Note dead code and oddities. Do not delete them during onboarding.
- Separate what you verified from what you inferred from names.

## Output format
1. One paragraph. What this is, the stack and its state.
2. How to start it and how to test it, with the exact commands and whether they worked.
3. Folder map, one line each.
4. The traced request, file by file.
5. Data map. Main tables and who writes them.
6. Outside services and timed jobs.
7. Risks and surprises, ranked.
8. Where your change should go and what it will touch.
9. Questions for the person who knows the project.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`debug-and-fix` once you know where to look. `safe-refactor` before reshaping what you found. `project-handover` turns the map into lasting documents.

## Limits
Say how much of the code you read as a share, which commands you ran, and which parts of the map are inferred from names. Say what you could not check without production access.
