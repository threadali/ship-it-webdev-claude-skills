---
name: task-breakdown
description: Break a spec, a feature or a whole web project into small ordered tasks, each with the files it touches, what it depends on, a check that proves it is done and a rough size, with the riskiest unknown first and work that can run in parallel marked. Use when asked to plan the work, make an implementation plan, a build plan, a task list, tickets or milestones, to estimate a feature, to split a task that feels too big, or before handing work to several developers or agents.
metadata:
  version: 1.0.0
---

# Task breakdown

A plan is good when any single step can be finished, checked and committed in one sitting. This skill cuts a piece of work into steps of that size and puts them in an order that surfaces bad news early.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) plans its builds.

## Before you start (restate in four lines)
1. The goal and the spec or request it comes from.
2. The codebase, the stack and how the app is started and tested.
3. Who will do the work. One person, a team or several agents.
4. What is fixed (deadline, launch date, parts that must not change).

## The method
1. **Read the code first.** Find where the change lands, what already exists that can be reused and how similar features were built. A plan written without reading the code is a guess.
2. **Find the walking skeleton.** The thinnest path that goes through every layer once, from the screen to the data and back. That is task one.
3. **List the unknowns.** A library nobody has used, an outside service, a data move, a performance doubt. Each unknown becomes an early task with a time limit and a yes or no answer.
4. **Slice by what the user can do**, not by layer. "Customer can reset a password" is a slice. "Build all the models" is a layer and proves nothing until the end.
5. **Size every task** with the table. Split anything large.
6. **Give every task a check.** A test name, a command with the expected output, or a click path with what should appear.
7. **Order and group.** Dependencies first, risk early, parallel work marked with the files each owns so two workers never edit the same file.
8. **Put a checkpoint** after each group. The app runs, the checks pass, the work is committed.

## Sizes
| Size | Means | Action |
|---|---|---|
| Small | One or two files, under an hour | Keep |
| Medium | Three to five files, a few hours | Keep |
| Large | More than five files or more than a day | Split |
| Unknown | Cannot be sized yet | Add a time boxed spike before it |

## What a task looks like
| Field | Example |
|---|---|
| Task | Customer can request a password reset email |
| Files | `auth/views.py`, `auth/emails.py`, `templates/reset_request.html` |
| Depends on | Task 2 (mail sending behind an adapter) |
| Check | `pytest tests/auth/test_reset.py` passes and the email shows in the local mail log |
| Size | Medium |
| Can run beside | Task 5 (touches only `billing/`) |

## Rules that matter
- Outside services sit behind an adapter with a fake from the first task, so the app runs with no account and no spend.
- Every task leaves the app working. No task ends with the build broken.
- A commit after every task. Lost work costs more than small commits.
- Schema changes get their own task and never share one with the code that depends on them.
- No task called "testing" at the end. Each task carries its own check.
- When the plan cuts scope to fit a date, say what was cut and who decides.

## Output format
1. The goal in one sentence and the assumptions taken.
2. Unknowns and the spike planned for each.
3. The task table in order, with task, files, depends on, check, size and parallel group.
4. Checkpoints and what must be true at each.
5. What is out of this plan.
6. Open questions, three at most, each with the recommended answer.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`feature-spec` comes before this. `thin-slice-build` carries the plan out. `architecture-decision` settles the unknowns that are design choices.

## Limits
Say which parts of the code you read and which you did not. Sizes are estimates from reading, not promises. Say so.
