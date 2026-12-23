---
name: safe-refactor
description: Refactor or modernise working code without changing what it does, by pinning current behaviour with tests first, moving in small reversible steps, keeping structure changes apart from behaviour changes and replacing old parts gradually behind a stable interface. Covers cleaning up a long file or function, removing duplication, upgrading a framework or a major dependency, and moving a legacy site or app to a new stack piece by piece. Use when asked to refactor, clean up, simplify, restructure, modernise or rewrite code, to upgrade a dependency or framework, to pay down tech debt, or to migrate legacy code.
metadata:
  version: 1.0.0
---

# Safe refactor

A refactor is finished when the code is easier to work with and nobody who uses the product can tell anything happened. This skill gets there in steps small enough that each one can be checked and undone.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) improves code that is already live for clients.

## Before you start (restate in four lines)
1. What is hard today and what should be easier afterwards. A refactor needs a reason.
2. The code in scope and the code that must not be touched.
3. The safety net. What tests exist, whether they pass and what they miss.
4. The limit. How long this may take before it must show a result.

## The method
1. **Ask whether to do it at all.** Code that is ugly but stable and rarely changed is usually best left alone. Refactor where change is frequent and painful.
2. **Pin the behaviour.** Before touching anything, write tests that record what the code does now, including the odd cases. Record current behaviour even where it looks wrong. Bugs are fixed separately.
3. **Pick one move** from the table. One kind of change at a time.
4. **Make the move in the smallest step** that leaves everything passing.
5. **Run the tests. Commit.** Every few minutes. A red test means undo the last step, not debug forward.
6. **Repeat** until the stated pain is gone. Then stop. Do not keep going because it feels good.
7. **Compare before and after** from the outside. Same inputs, same outputs, same queries or fewer.

## Common moves
| Pain | Move |
|---|---|
| A function nobody can follow | Extract named pieces, one at a time, without changing the logic |
| The same code in three places | Extract it on the third copy, not the second |
| A file that does many jobs | Move one job out behind a clear interface |
| Names that mislead | Rename with the tool's rename, one name per commit |
| Deep nesting | Return early for the unusual cases |
| A giant conditional on type | One small handler per case |
| Hidden dependencies | Pass them in so they can be seen and faked |
| Dead code | Remove it in its own commit after proving nothing calls it |

## Upgrades and replacements
- **Dependencies.** Read the changelog between your version and the target. Upgrade one major version at a time. Run the tests and the app at each step.
- **Framework upgrades.** Clear every deprecation warning on the current version first. The warnings are the upgrade guide.
- **Replacing an old part.** Put a stable interface in front of it. Build the new part behind the same interface. Send a small share of work to the new part, compare results, increase, then retire the old part. The old part keeps working until the day it is switched off.
- **Never a big rewrite in one go** when the product is live. The old system holds years of fixes that nobody remembers.

## Rules that matter
- Structure and behaviour never change in the same commit. If you find a bug, write it down and finish the step first.
- No refactor without a test that would notice a mistake. If the code cannot be tested, the first step is making it testable with the least possible change.
- Public interfaces, URLs, data formats and database columns stay the same unless a migration plan says otherwise.
- Do not refactor code outside the stated scope because you happened to open it.
- Retiring or removing a feature, a file others use or an old system asks the owner first, and offers a way to keep it switched off but restorable.
- If the limit is reached, stop at a working commit and report where you are.

## Output format
1. The pain and how it was measured or shown.
2. The safety net added before the work.
3. The moves made, in order, each with its commit.
4. Proof that behaviour is the same. Tests, outputs compared, queries counted.
5. What was found and left alone, such as bugs and dead code.
6. What is next, if anything.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`codebase-onboarding` before working in unfamiliar code. `test-strategy` for the pinning tests. `database-migration` when the data shape must change too. `pull-request-review` on the result.

## Limits
Say what the pinning tests cover and what they do not. Say that behaviour outside the tested paths is assumed unchanged, not proven.
