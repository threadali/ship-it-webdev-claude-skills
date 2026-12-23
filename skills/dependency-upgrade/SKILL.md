---
name: dependency-upgrade
description: Update the packages a website or web app depends on without breaking it, by listing what is outdated or has a known vulnerability, sorting the updates by risk, taking patch and minor updates in one small batch and each major update alone, reading the changelog for breaking changes, running the tests and the app after every step and keeping the lockfile honest. Works with npm, pnpm, yarn, pip, Poetry, uv, Composer and Bundler. Use when asked to update or upgrade dependencies or packages, fix npm audit or pip audit findings, handle Dependabot or Renovate pull requests, bump a framework or runtime version such as Node, Python, PHP, React, Next.js, Django or Laravel, fix an install that broke after an update, resolve a lockfile conflict, or remove unused packages.
metadata:
  version: 1.0.0
---

# Dependency upgrade

Old packages are a slow leak. Each month of waiting makes the next update bigger and the security notice more urgent. This skill updates in small steps that can each be undone, so a break points at one package and not at forty.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) keeps client sites and its own apps current. One risky change per commit, and the app is opened after every step.

## Before you start (restate in four lines)
1. The package manager and the lockfile, read from the repository.
2. Why now. A security notice, a version going out of support, a feature that needs a newer version or routine upkeep.
3. The safety net. Do the tests pass before you touch anything, and can you start the app?
4. What must not change. A pinned version with a reason, a runtime the host cannot move past.

## The method
1. **Get a green start.** Install from the lockfile, run the tests, start the app. If it is red before you begin, stop and say so. You cannot tell your break from an old one.
2. **List what is behind** with the commands in the table below. Save the output.
3. **List what is vulnerable** with the audit command. Note the severity and whether the package is used in production or only in development.
4. **Sort every update into a risk group** with the risk table. Write the plan as a short table before changing anything.
5. **Take the safe batch first.** Patch and minor updates of well behaved packages, together, in one commit. Install, test, open the app.
6. **Take each major update alone.** Read its changelog or migration guide for breaking changes, search the code for each changed API, change the code, test, open the app, commit.
7. **Fix what the audit still shows.** If a fix needs a major update of a parent package, treat it as step 6. If no fix exists, say what the exposure really is and what limits it.
8. **Remove what is unused.** A package nobody imports is risk with no return. Search for imports before removing and ask first.
9. **Finish.** Run the full suite and a production build, then start the app and use the flows that touch the updated packages.

## Commands by package manager
| Manager | What is outdated | Known vulnerabilities | Install from the lockfile |
|---|---|---|---|
| npm | `npm outdated` | `npm audit` | `npm ci` |
| pnpm | `pnpm outdated` | `pnpm audit` | `pnpm install --frozen-lockfile` |
| yarn | `yarn outdated` or `yarn upgrade-interactive` | `yarn npm audit` | `yarn install --immutable` |
| pip | `pip list --outdated` | `pip-audit` | `pip install -r requirements.txt` |
| Poetry | `poetry show --outdated` | `pip-audit` | `poetry install --sync` |
| uv | `uv pip list --outdated` | `pip-audit` | `uv sync --frozen` |
| Composer | `composer outdated --direct` | `composer audit` | `composer install` |
| Bundler | `bundle outdated` | `bundle audit` | `bundle install --frozen` |

If an audit tool is not installed, say so and give the install command. Do not install it without asking.

## Risk groups
| Group | Examples | How to take it |
|---|---|---|
| Low | Patch and minor updates of libraries with tests around them. Type packages, linters, formatters | One batch, one commit |
| Medium | Minor updates of the framework, the ORM, the auth library, the payment library, the build tool | Small batches by area, read the release notes |
| High | Any major version. The runtime itself. Anything that touches the database driver, sessions or money | One at a time, with the changelog read and a commit each |
| Hold | A version pinned for a stated reason, or a major that needs work nobody has approved | Leave it, write down why and when to look again |

A version before 1.0 can break on a minor update. Treat `0.x` minor updates as major.

## When an update breaks something
| Sign | Move |
|---|---|
| Install fails on a peer or version conflict | Read which two packages disagree. Update them together, or hold both. Do not reach for force flags |
| Tests fail after the safe batch | Revert the batch, then update half of it. Halve again until one package is left |
| Build passes, a page breaks at runtime | Check the changelog for changed defaults. Defaults break more apps than removed functions |
| Types fail and behaviour is fine | Update the matching type package to the same major |
| The lockfile has a merge conflict | Take the main branch's lockfile, then run the install again. Never edit a lockfile by hand |
| A fix exists only in a major you cannot take yet | Check whether the vulnerable code path is reachable in this app, limit it, and plan the major as its own task |

## Rules that matter
- Never run a blanket force fix such as `npm audit fix --force`. It takes major updates without reading them.
- One major update per commit. The commit message names the package, the old and new version and what had to change.
- The lockfile is committed with the change that caused it, and the pipeline installs from it.
- Do not bypass a conflict with flags such as `--legacy-peer-deps` or `--ignore-platform-reqs` unless you say what is being ignored and why it is safe.
- A new package gets a look before it is added. Who maintains it, when it was last released, how many packages it pulls in, its licence.
- Removing a package, or moving the runtime version the host runs, waits for the person's yes.
- Tests passing is not the end. Start the app and use the part the package serves.

## Output format
1. The start state. Tests and app before any change.
2. The plan table. Package, from, to, group, why.
3. What was updated, one line per commit, with the check that passed after it.
4. What was held and why, with the date to look again.
5. The audit before and after, by severity.
6. What was not checked.

## A plan table, as an example
| Package | From | To | Group | Note |
|---|---|---|---|---|
| eslint, prettier, @types/node | various | latest minor | Low | One batch |
| axios | 1.6.2 | 1.7.9 | Low | Fixes a published advisory, in the same batch |
| stripe | 14.25.0 | 14.25.1 | Medium | Patch, but it touches money. Own commit, test checkout with the test key |
| next | 14.2.5 | 15.x | High | Major. Changed caching defaults and async request APIs. Own task with the migration guide |
| node (runtime) | 18 | 22 | High | 18 is out of support. Check the host supports 22 first |
| moment | 2.29.4 | hold | Hold | In maintenance mode. Replacing it is a refactor, not an update |

## Related skills
`safe-refactor` when an upgrade needs code restructured or a framework replaced piece by piece. `test-strategy` when there are too few tests to trust the upgrade. `ci-pipeline` so every update pull request is tested the same way. `debug-and-fix` for a break you cannot place. `verify-before-done` before you report.

## Limits
Say which commands you ran and which outputs you only read. An audit lists known advisories and says nothing about unknown ones. Whether a vulnerable function is reachable in this app is a judgement, so mark it as one. Behaviour in production was not seen unless the update was deployed and watched.
