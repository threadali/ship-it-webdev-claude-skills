---
name: debug-and-fix
description: Find the root cause of a bug and fix it once with systematic debugging, by reproducing it, reading the full error, narrowing where it starts, testing one hypothesis at a time, fixing the cause and not the symptom, and adding a test that fails without the fix. Covers errors and stack traces, wrong output, broken pages, failing tests, flaky tests, bugs that only happen in production and things that worked yesterday. Use when asked to debug, fix a bug or an error, find out why something is not working, read a stack trace or logs, fix a failing or flaky test, or when a first fix did not hold.
metadata:
  version: 1.0.0
---

# Debug and fix

Guessing feels fast and is slow. Each guess that does not work leaves the code a little more confused. This skill finds the cause before changing anything, so the fix is small and the bug stays gone.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) handles bugs on client sites and its own apps. Reproduce it with a test first, then make the test pass.

## Before you start (restate in four lines)
1. What happens, in the reporter's words, with the exact error text.
2. What should happen.
3. Where and when. Environment, browser, user, time, how often.
4. What changed recently. A deploy, a dependency, data, settings.

## The method
1. **Read the whole error.** The message, the full stack trace, the first line that is your code. Most errors say what is wrong when read slowly.
2. **Reproduce it.** Find the smallest set of steps that makes it happen every time. No reproduction, no fix. If it cannot be reproduced, add logging and wait for it. Do not change code on a hunch.
3. **Write the failing test** when you can. It is the reproduction in a form that stays.
4. **Narrow the place.** Use the table below to halve the search until one function or one line is left.
5. **Form one hypothesis** that explains every symptom, including the odd ones. Write it down.
6. **Test the hypothesis** with one small change or one observation. Predict the result before you look.
7. **Fix the cause.** Ask why it was possible. A missing check, a wrong assumption, a shared piece of state. Fix that, at the place it starts.
8. **Prove it.** The failing test passes, the original steps work, the full suite still passes.
9. **Look for siblings.** Search for the same mistake elsewhere and say what you found.

## Ways to narrow the search
| Clue | Move |
|---|---|
| It worked before | Find the last good version and bisect the commits between |
| It works on one machine and not another | Compare versions, settings names, data and time zone |
| It fails for one user | Compare that user's data with one that works |
| It fails sometimes | Suspect timing, order, shared state, caches or a retry. Run it many times and log the order of events |
| It fails only in production | Suspect settings, data size, real services, a cache or a proxy. Read the logs for that request |
| Wrong value on screen | Follow the value backwards. Screen, state, response, handler, query, row |
| No error at all | Suspect a swallowed exception or a path that never runs. Log at the entry and exit |
| A test fails alone or only with others | Suspect state left behind by another test |

## Signs you are fixing a symptom
- The fix is a check for the bad value with no idea where the value came from.
- The fix is a retry, a delay or a bigger timeout.
- The fix makes the test pass by changing the test.
- You cannot explain why the old code failed.
- You are on the third attempt. Stop, go back to step 4 and question the hypothesis.

## Rules that matter
- One change at a time. Undo a change that did not help before trying the next.
- Never change code to see what happens in production.
- Keep the evidence. The error text, the steps, the log lines.
- Do not tidy nearby code while debugging. The diff should be the fix and its test.
- Never read or print secrets while inspecting settings. Compare names, not values.
- If the cause is in data, fixing the code is half the job. Say what must happen to the bad rows and ask before changing them.

## Output format
1. The cause in one sentence.
2. How to reproduce it.
3. How you found it, briefly, with the evidence.
4. The fix and why it sits where it does.
5. The test that now guards it.
6. The same mistake elsewhere, if any.
7. What you could not confirm.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`codebase-onboarding` when the code is unfamiliar. `test-strategy` for the guard test. `production-incident` when the bug is live and hurting users right now. `verify-before-done` before you report it fixed.

## Limits
Say whether you reproduced the bug yourself or reasoned from the report, in which environment, and whether the fix was seen working in the place where the bug was reported.
