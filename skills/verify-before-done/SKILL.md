---
name: verify-before-done
description: Prove that work is really finished before saying so, by running the checks fresh, starting the app the way its owner would, doing one real action, reading the result and reporting with evidence, including what is still a stand in and what was not checked. Use when you are about to claim a task is done, fixed, working or passing, before committing, opening a pull request or handing over, after every merge, and whenever tests pass but nobody has opened the app. Also use when asked "is it done", "does it work" or "did you test it".
metadata:
  version: 1.0.0
---

# Verify before done

"Done" means a person can use it. It does not mean the code was written, and it does not mean the tests are green. This skill is the last step of every task. It replaces confidence with evidence.

**Source.** Built from a rule the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) works by. Never report done on tests alone.

## Before you start (restate in three lines)
1. What was asked for, in the requester's words.
2. What you are about to claim.
3. How the owner starts and uses this. The command, the address, the login.

## The method
1. **Reread the request** and any list of feedback. Check each point against what was built. People should not have to say a thing twice.
2. **Run the checks now.** Tests, type checks, lint, build. A result from an hour ago does not count. Read the full output, including the count of tests run.
3. **Start the app the way the owner would.** The documented command, a clean start, the real address.
4. **Do one real action** for each thing you changed. Load the page, sign in, press the button, submit the form, call the endpoint.
5. **Look at the result.** Read the screen or the response. For anything visible, take a screenshot at a small and a large window and read it.
6. **Check one thing that should not have changed.** The page next door, the old feature that shares the code.
7. **Read the diff once more.** No debug output, no commented out code, no stray files, no secrets.
8. **Stop what you started.** Servers, watchers, browsers.
9. **Report with evidence**, including what is not real yet.

## Claim and proof
| Claim | Needs |
|---|---|
| Tests pass | The command and its output from this run, with the number passed and failed |
| The bug is fixed | The original steps now give the right result, and a test that failed before now passes |
| The page works | The page loaded in a browser, with what was seen or a screenshot |
| The endpoint works | A real request and its response |
| The build succeeds | The build command finished with exit code 0 |
| It matches the design | A side by side at two sizes with the differences listed |
| Nothing else broke | The full suite ran, and one nearby feature was tried by hand |
| It is deployed | The live address answered with the new version |

## Words that need evidence behind them
Should, probably, seems to, I believe, looks correct. If one of these is in your report, either run the check that removes it or say plainly that it was not checked.

## What to say when it is not done
- What works, with proof.
- What does not, with the exact error.
- What you tried.
- What you would do next and what you need.

A clear "not yet, and here is why" is worth more than a hopeful "done".

## Rules that matter
- No completion claim without a check run in this session.
- Never count a check you did not see finish. Read the output, not the summary line.
- Never hide a failing check, a skipped test or a stand in.
- Do it again after every merge. A merge is new code.
- If you could not run something, say so and say why. Do not word around it.
- Evidence is short. The command, the key lines, the screenshot. Not the whole log.

## Output format
1. The conclusion in one sentence. Done, partly done or not done.
2. What was asked, point by point, each marked done or not.
3. Evidence for each claim. Command and result, or what was seen.
4. What is a stand in or a fake.
5. What was not checked and why.
6. How to try it. The start command, the address, the login and what to click.
7. Open questions.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`browser-e2e-test` for the real action in a browser. `test-strategy` for the checks themselves. `pull-request-review` after this, not instead of it. `project-handover` when the work leaves your hands.

## Limits
This skill proves what was run. Say which environment that was. Something seen working locally has not been seen working in production.
