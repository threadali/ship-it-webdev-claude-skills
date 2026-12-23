---
name: pull-request-review
description: Review a pull request, a diff, a branch or a file the way a careful senior developer would, checking that it does what was asked, then correctness, security, data safety, performance, tests and readability, and returning findings ranked as must fix, should fix or small note, each with the file and line, a concrete failure case and a suggested fix. Use when asked for a code review, to review a PR or my changes, to check code before merging, to audit AI written code, to find bugs or security holes in a diff, or to give feedback on someone's code. Load it for every review, even a diff of a few lines, because short changes hide the worst bugs.
metadata:
  version: 1.0.0
---

# Pull request review

A review earns its keep by catching what the author could not see, and by being specific enough to act on. This skill reads a change in a fixed order and reports only findings it can back with a failure case.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) reviews code before it reaches a client site.

## Before you start (restate in three lines)
1. What the change is meant to do. The ticket, the spec or the author's description.
2. What you are reviewing. The diff, the branch or the files, and against which base.
3. The project's own rules. Style, patterns, test expectations.

## The method
1. **Understand the intent first.** If you cannot say what the change is for, ask or say so. A change cannot be judged against an unknown goal.
2. **Read the whole diff once** without commenting, then read the code around each change. Bugs live where new code meets old.
3. **Check scope.** Every changed line should trace to the request. Flag drive by edits and anything left out that the request needs.
4. **Go through the passes** in the table, in order. Stop adding small notes once a must fix is found that will reshape the change.
5. **Prove each finding.** State the input or sequence that makes it fail. If you cannot, mark it as a question, not a bug.
6. **Run it when you can.** Check out the branch, run the tests, try the main path and one edge.
7. **Write the review.** Verdict first, then findings by severity.

## The passes
| Pass | Look for |
|---|---|
| Does it do the job | Meets every acceptance point. Handles empty, error and repeat cases |
| Correctness | Off by one, null and undefined, wrong comparisons, time zones, rounding, state that goes stale, races between requests |
| Security | Input trusted without checks, missing permission check on the record, injection, secrets in code or logs, unsafe redirects, files handled without limits |
| Data safety | Writes without a transaction, migrations that lock or cannot be reversed, deletes with no way back |
| Performance | A query per row, missing index, whole tables loaded, work repeated in a loop, large assets on the page |
| Errors | Swallowed exceptions, vague messages, no timeout on outside calls |
| Tests | New behaviour has a test that would fail without the change. Tests check results, not implementation details |
| Readability | Names say what things are. No dead code, no leftover debug output, no needless abstraction |
| Fit | Follows the patterns of the codebase. No new dependency without a reason |

## Severity
| Level | Means | Example |
|---|---|---|
| Must fix | Wrong result, data loss, security hole or a broken build | Another customer's order can be read by changing the identifier |
| Should fix | Works today but will hurt soon | A query per row on a list that will grow |
| Small note | Taste or polish, author's choice | A clearer name |
| Question | You could not prove it either way | Is this value ever empty |

## How to write a finding
State where, what happens, how to trigger it and what to do instead. For example, in `orders/views.py` line 48 the lookup uses the identifier from the URL without the customer filter, so a signed in user who changes the number in the address reads someone else's order. Add the owner to the query.

## Rules that matter
- Review the code, not the author. Say what the code does.
- Praise what is good when it teaches something. Skip empty praise.
- Do not flag problems that were there before the change as if the change caused them. Mention them separately.
- Do not demand a rewrite to your own taste when the code is correct and fits the codebase.
- Never approve what you did not read. Say which files you skipped.
- A clean review still says what was checked.

## Output format
1. Verdict. Ready, ready after must fixes, or needs rework, in one sentence.
2. What the change does, in your words, so the author can spot a misread.
3. Findings table with level, file and line, what fails and how, and the suggested fix.
4. Questions.
5. What you ran and what you did not check.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`git-workflow` for the pull request itself. `debug-and-fix` when a finding needs tracing. `test-strategy` for missing tests. `verify-before-done` for the author before asking for review.

## Limits
Say whether you ran the code or only read it, how much of the surrounding code you opened, and that behaviour under real load and real data was not observed.
