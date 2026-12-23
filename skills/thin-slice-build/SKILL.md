---
name: thin-slice-build
description: Build a feature, a website or a whole app in thin vertical slices that each work, starting with a walking skeleton where every screen and step works at a basic level with fakes behind adapters for outside services, then deepening one slice at a time with a check and a commit after each. Use when asked to build, implement or scaffold a feature, an MVP, a prototype or a new project, to start coding from a plan, or whenever a change touches more than one file. Also use when a build has grown large with nothing working yet.
metadata:
  version: 1.0.0
---

# Thin slice build

Big changes that only work at the end rarely work at the end. This skill keeps the app running the whole way through. You always have something that can be opened, tried and shown, and no step can lose more than an hour of work.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) builds its own web apps. Complete thin skeleton first, then depth one feature at a time.

## Before you start (restate in four lines)
1. The goal and the spec or plan it comes from.
2. The command that starts the app and the command that runs the tests.
3. The slice you will build first and how you will show it works.
4. What is out of bounds. Files, features and behaviour that must not change.

## The method
1. **State your reading of the task in one line** before touching a file. If a simpler path exists, say so now.
2. **Build the skeleton.** Every screen, route and step exists and connects, each doing the least it can. Hard coded data is fine. The point is that the whole path can be walked.
3. **Put fakes behind adapters.** Payments, email, maps, AI, any outside service. One small interface, one fake that works offline, the real one added later. The app must run with no account, no key and no spend.
4. **Pick one slice** and deepen it. One thing a user can now do that they could not do before.
5. **Write the check first** when it is cheap. A test that fails, then passes.
6. **Make the smallest change** that passes the check. Touch only the lines the slice needs.
7. **Run it.** The check, then the app itself. Look at the screen or call the endpoint.
8. **Commit.** A working step with a message that says what the user can now do.
9. **Repeat** from step 4. Stop and review after every three or four slices.

## The slice cycle
| Step | Done when |
|---|---|
| Choose | You can say the slice in one sentence that starts with a user |
| Check | A test or a written click path exists and fails for the right reason |
| Change | The check passes and nothing else was touched |
| Run | The app starts and the slice works when used by hand |
| Commit | The work is saved with a clear message |

## Simplicity rules
- Write the least code that solves the stated problem. No options, hooks or layers for a future nobody asked for.
- No abstraction until the third time you need it.
- Reuse what the codebase already has before adding a dependency.
- Follow the patterns already in the project, including names and file layout.
- Change only what the task requires. Tidy only the mess your own change made. Mention other mess and leave it.
- If a senior developer would call it overbuilt, it is.

## When a slice goes wrong
- Two failed attempts in a row means stop and find the cause. Do not try a third variation of the same idea.
- If the slice turned out to be large, split it and commit the part that works.
- If the plan was wrong, say so, update the plan and carry on. Do not quietly build something else.

## Rules that matter
- The app works after every commit. Never commit a broken build to move on.
- Never weaken or delete a test to get a green result. Fix the code or say the test is wrong and why.
- Never commit secrets or real customer data. Settings come from the environment.
- Tests run against fakes. No paid service is called from a test.
- Anything that removes or switches off existing behaviour stops for a yes from the owner first.
- A decision you took without asking is written down where the project keeps its decisions.

## Output format
1. What can be used now, in one or two sentences.
2. Slices finished, each with its check and its commit.
3. What is still a stand in or a fake.
4. What was decided without asking and why.
5. What is next and what needs the owner.
6. How to start it and what to try.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`task-breakdown` supplies the slices. `frontend-build` and `backend-build` for the work inside a slice. `verify-before-done` before you report. `git-workflow` for the commits.

## Limits
Say what you ran and what you saw. Say which parts are faked and which outside services were never called for real.
