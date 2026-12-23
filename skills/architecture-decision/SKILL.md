---
name: architecture-decision
description: Make and record a technical decision for a website or web app, such as which framework, database, hosting, auth, CMS or outside service to use, or whether to split or keep a monolith, by comparing two or three real options against the project's needs and writing a short decision record with the reason, the cost and when to revisit. Use when asked which stack to choose, how to architect or structure an app, to compare frameworks or hosts, to write an ADR or decision record, to review a system design, or before adding a new dependency or service.
metadata:
  version: 1.0.0
---

# Architecture decision

Most architecture mistakes are not wrong choices. They are choices nobody wrote down, made for needs the project never had. This skill picks the plainest option that meets the real needs and leaves a record the next developer can follow.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) chooses stacks for client sites and its own products.

## Before you start (restate in five lines)
1. The decision to make, as a question.
2. What the product must do in the next 12 months, with real numbers where known (visitors, records, users at once).
3. Who builds it and who keeps it running, and what they already know.
4. Hard limits. Budget, hosting already paid for, rules on where data may live, a date.
5. What already exists that the choice must fit.

## The method
1. **Write the needs before the options.** Five to eight lines, each one something you could measure or demonstrate.
2. **Pick two or three real options.** Always include the boring one (the stack the team already runs) and doing nothing.
3. **Score each option against the needs** with the table below. Use evidence. A page of documentation, a quick test, a price list, a past project.
4. **Run a spike for any doubt that decides the outcome.** One hour to one day, a yes or no question, throwaway code.
5. **Choose the simplest option that meets every need.** Extra power that no need asks for counts against an option because someone has to run it.
6. **Name what you give up.** Every choice has a cost. Write it down while it is fresh.
7. **Write the record** in the format below and store it with the code.

## What to weigh
| Question | Why it matters |
|---|---|
| Does it meet each stated need | The only test that counts |
| Can the team run it at 3 am | A tool nobody understands is a risk, not an asset |
| What does it cost per month at today's size and at ten times | Pricing cliffs arrive suddenly |
| How hard is it to leave | Data export, standard formats, how much code is tied to it |
| How does it fail | What users see when it is down and how you find out |
| Is it kept up to date | Recent releases, security fixes, clear upgrade path |
| What does it add to every later task | Build time, deploy steps, things to learn |

## Defaults that are right more often than wrong
- One codebase and one database until a measured problem says otherwise.
- A relational database for business data.
- Rendering on the server for pages that must be found in search.
- Sessions and auth from the framework or a proven provider. Never hand rolled.
- Background jobs only when a request would take longer than a person will wait.
- A new dependency needs a reason that a few lines of your own code cannot meet.

These are starting points. The needs win when they disagree.

## Rules that matter
- No option is recommended because it is new or popular.
- Numbers are measured, quoted from a source or marked as an estimate.
- A decision that removes or replaces something already in use says so at the top and lists what must be moved.
- Paid services are named with their price and the size at which the price jumps.
- The record is short. One page.

## Output format (the decision record)
1. Title with a number and a date.
2. Status. Proposed, accepted, replaced by another record.
3. Context. The question and the needs.
4. Options considered, with the score table.
5. Decision and the main reason in two sentences.
6. What we give up and the risks we accept.
7. When to revisit. A number or an event, such as passing 100,000 records or adding a second region.

Save it as `docs/decisions/0001-short-title.md` or in the project's own decisions file.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`feature-spec` supplies the needs. `api-contract` and `database-migration` carry the decision into the build. `task-breakdown` plans the spike.

## Limits
Say which options you tested and which you judged from documentation only. Prices and limits change, so give the date you read them.
