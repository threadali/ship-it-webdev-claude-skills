---
name: test-strategy
description: Decide what to test and at which level for a website or web app, then write tests that catch real bugs, with unit tests for rules and calculations, integration tests for endpoints and the database, a few end to end tests for the flows that earn money, fakes for outside services and a failing test first for every bug fix. Works with Jest, Vitest, pytest, PHPUnit, RSpec, Playwright or any test runner. Use when asked to write tests, add test coverage, plan testing, do TDD, test an API or a component, mock a service, fix slow or flaky tests, or decide what is worth testing.
metadata:
  version: 1.0.0
---

# Test strategy

Tests exist so you can change code without fear. A suite earns that trust when it fails for real bugs and stays quiet otherwise. This skill picks the few tests that buy the most confidence and writes them so they keep working as the code changes.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) tests its own web apps. Tests run on fakes, and passing tests alone never count as done.

## Before you start (restate in four lines)
1. What is being tested. A new feature, a bug fix, old code with no tests.
2. The stack, the test runner and how tests are started.
3. What exists. The current tests, whether they pass, how long they take.
4. What would hurt most if it broke. Money, data, sign in, the main thing users come for.

## The method
1. **List the behaviours**, not the functions. What must be true for the user or the caller.
2. **Rank by risk.** How bad if it breaks, how likely it is to break. Test the top of the list first.
3. **Choose the level** for each using the table below. Use the lowest level that can really catch the failure.
4. **Write the test before the code** for bug fixes and for rules with clear inputs and outputs. See it fail for the right reason.
5. **Arrange, act, assert.** One behaviour per test, a name that reads as a sentence, the expected value written out.
6. **Fake the outside world at the edge.** Payment, email, clock, network. Never the code under test.
7. **Run the one test while you work** and the whole suite once at the end.
8. **Break the code on purpose** once to confirm the test notices.

## Which level
| Level | Good for | Count | Speed |
|---|---|---|---|
| Unit | Rules, calculations, parsing, formatting, edge values | Many | Milliseconds |
| Integration | An endpoint with a real test database, a query, permissions, a form handler | Some | Fast |
| Component | A screen piece with its states, driven as a user would | Some | Fast |
| End to end | Sign up, sign in, checkout, the core job, on a running app in a browser | A handful | Slow |
| Contract | Two sides agree on a data shape | One per shared shape | Fast |

## Cases worth a test
| Kind | Examples |
|---|---|
| Edges | Zero, one, many, the maximum, one past the maximum |
| Empty and missing | Empty string, no rows, missing field, null |
| Wrong input | Wrong type, too long, bad format, unexpected characters |
| Permission | Signed out, wrong role, someone else's record |
| Repeat and order | Same request twice, steps out of order |
| Time | Midnight, month end, time zones, daylight saving |
| Money | Rounding, currency, discounts stacking, negative totals |
| Failure | The outside service times out or returns an error |

## What makes a test good
- It fails when the behaviour breaks and only then.
- It checks what comes out, not how the code got there. Refactoring should not break it.
- It reads like a short story. Setup, action, expected result.
- It builds its own data and leaves nothing behind for the next test.
- It never waits a fixed number of seconds. It waits for a condition.
- It never depends on the real clock, the network or the order tests run in.

## Flaky and slow tests
- A test that sometimes fails is a bug in the test or the code. Find which. Do not retry it into silence.
- Usual causes are shared state, timing, real time, random data and order.
- Move slow checks down a level where they still catch the failure.

## Rules that matter
- Never delete, skip or loosen a test to get a green run. Fix it or say why it was wrong.
- Coverage is a torch, not a target. Use it to find untested risk, not to chase a number.
- No test calls a paid or live outside service.
- No real customer data in fixtures.
- A bug fix without a test that fails first is not finished.
- Passing tests show the tested paths work. They do not show the product works. Run it too.

## Output format
1. The behaviours ranked by risk.
2. The test plan table with behaviour, level, cases and what is faked.
3. The tests written, with file names and how to run them.
4. The result of the run, with numbers.
5. What is still untested and why that is acceptable or not.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`browser-e2e-test` for the browser flows. `debug-and-fix` for the failing test first. `verify-before-done` for the step after the suite is green. `safe-refactor` when old code must be pinned first.

## Limits
Say which tests you ran and their result, which you wrote but could not run, and which risks have no test yet.
