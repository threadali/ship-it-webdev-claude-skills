---
name: feature-spec
description: Turn a rough idea, a client request or a ticket into a one page feature spec with the problem, the users, what is in and out of scope, user stories, acceptance criteria you can test, edge cases and open questions with a recommended answer for each. Use when asked to write a spec, a PRD, requirements, user stories or acceptance criteria, to scope a feature, a website or an app, to plan before coding or work spec first, or when a request is too vague to build safely. Load it before any build that touches more than one screen.
metadata:
  version: 1.0.0
---

# Feature spec

Most rework comes from building the wrong thing well. This skill turns a loose request into one page that a developer can build from and a client can say yes or no to, before a line of code is written.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) plans client websites and its own web apps.

## Before you start (restate in five lines)
1. Who asked and what they said, in their words.
2. Who will use it and what they are trying to get done.
3. What exists today (the code, the site, the manual way people cope now).
4. The deadline or the size limit, if any.
5. Your reading of the request in one sentence. If the words can mean two things, take the fuller meaning and say which you took.

## The method
1. **Read what was supplied** in full. Screenshots, documents, the current screens, the old tickets. Say which you used.
2. **Write the problem**, not the solution. One paragraph on what hurts today and for whom.
3. **Treat every example as an example.** A sample the requester gave shows the kind of thing wanted. It is not the whole scope. List the other cases the same need implies and ask which are in.
4. **Draw the line.** A list of what is in and a list of what is out. The out list prevents more arguments than any other part of the page.
5. **Write the stories and the acceptance criteria** using the table below.
6. **Walk the unhappy paths.** Empty, slow, wrong, offline, not allowed, twice, too long, too many.
7. **List open questions**, at most three that block the build, each with what it changes and the answer you recommend. Everything else gets a stated default.
8. **Check for clashes** with what already exists. If the request undoes an earlier decision, say so plainly and propose a way through before anyone builds.

## How to write acceptance criteria
| Part | Good | Weak |
|---|---|---|
| Story | As a shop owner I can export this month's orders so my accountant gets one file | Add export |
| Criterion | Given 0 orders, the export button is disabled and says why | Handle empty state |
| Criterion | Given 50,000 orders, the file arrives by email within 5 minutes | Should be fast |
| Check | A named test, a command or a click path that proves it | "Works as expected" |

Each criterion is one sentence that can pass or fail. If nobody could write a test for it, rewrite it.

## Edge cases to ask about every time
| Case | Question |
|---|---|
| Empty | What shows before there is any data |
| Loading | What shows while it loads, and after 10 seconds |
| Error | What the person sees and what they can do next |
| Permission | Who may see it, change it and delete it |
| Repeat | What happens on a double click, a refresh or a second tab |
| Limits | The longest text, the largest file, the most rows |
| Removal | Whether delete is final or can be undone |
| Phone | Whether it must work at 360 pixels wide |

## Rules that matter
- No solution detail the requester did not ask for. No speculative settings, roles or options.
- Numbers come from the requester or are marked as an assumption.
- Anything that removes or switches off an existing feature is called out at the top of the page.
- The spec stays proposed until a person confirms it. Defaults are not approval.
- One page. A spec nobody reads protects nobody.

## Output format
1. Title and one sentence summary.
2. Problem and users.
3. In scope and out of scope.
4. Stories, each with its acceptance criteria and how each one is checked.
5. Edge cases and the decision for each.
6. Assumptions and defaults taken.
7. Open questions with what each changes and the recommended answer.
8. Size guess as small, medium or large with the reason.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`task-breakdown` turns the spec into steps. `architecture-decision` when the spec needs a new stack or service. `api-contract` when two sides must agree on data.

## Limits
Say which sources you read and which you could not open. Say that usage numbers, legal needs and budget were taken from the requester and not verified.
