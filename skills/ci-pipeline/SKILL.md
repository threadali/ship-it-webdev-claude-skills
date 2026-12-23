---
name: ci-pipeline
description: Set up or repair a CI pipeline for a website or web app so every pull request is linted, tested and built the same way before it can merge, with dependency caching, a service database for integration tests, secrets kept out of logs, least privilege tokens, pinned actions, a time limit on every job and a deploy step that waits for a person. Includes a small script that reads GitHub Actions workflow files and prints pass, warn or fail. Covers GitHub Actions first and applies to GitLab CI, Bitbucket Pipelines and CircleCI. Use when asked to set up CI or continuous integration, write or fix a GitHub Actions workflow, make tests run on every pull request, speed up a slow build, fix a pipeline or an install step that fails in CI but works locally, or require checks before merge.
metadata:
  version: 1.0.0
---

# CI pipeline

A pipeline is the one reviewer that never gets tired. It only helps when it is fast enough that nobody skips it and strict enough that a red run really blocks the merge. This skill builds that pipeline in small steps and checks the workflow file for the mistakes that leak secrets or burn build minutes.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) guards client sites and its own apps. The same commands run on a laptop and in the pipeline, and a person approves every production deploy.

## Before you start (restate in four lines)
1. The stack and the package manager, read from the repository and not guessed.
2. The commands that lint, test and build it today, and whether they pass on a clean checkout.
3. Where the code is hosted and what already runs there. Existing workflow files, required checks, branch rules.
4. What the pipeline must never do without a person. Deploy, publish a package, push a tag.

## The method
1. **Make it pass locally first.** Run install, lint, test and build from a clean checkout. A pipeline cannot fix a build that only works on one machine.
2. **Put the commands in the project**, as package scripts or a makefile, so the workflow file only calls them. People and the pipeline then run the same thing.
3. **Start with one job** that installs, lints, tests and builds on every pull request and on pushes to the main branch. Use the starter in the next section.
4. **Pin the runtime.** Read the version from the file the project already has, such as `.nvmrc`, `.python-version` or the engines field.
5. **Install from the lockfile.** `npm ci`, `pnpm install --frozen-lockfile`, `pip install -r` with pinned versions or `composer install`. Never a plain install that can pick new versions.
6. **Cache dependencies** keyed on the lockfile. Do not cache build output unless you have measured that it helps and it is keyed on the source.
7. **Add what integration tests need** as a service container, such as PostgreSQL or Redis, with a health check. Use fakes for outside services such as payments and email.
8. **Tighten it** with the table below. Permissions, time limits, cancel in progress runs, pinned actions.
9. **Run the script** on the workflow files and fix every fail.
10. **Make it required.** Tell the person which check names to mark as required on the main branch. You do not change repository settings yourself.
11. **Add deploy last**, as a separate job that needs the test job, runs only on the main branch and waits in a protected environment for a person's approval.

## A starter workflow for a Node project
```yaml
name: CI
on:
  pull_request:
  push:
    branches: [main]
permissions:
  contents: read
concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true
jobs:
  test:
    runs-on: ubuntu-24.04
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version-file: .nvmrc
          cache: npm
      - run: npm ci
      - run: npm run lint
      - run: npm test
      - run: npm run build
```
For Python swap in `actions/setup-python` with `cache: pip`, then `pip install -r requirements.txt` and `pytest`. For PHP use `composer install --no-interaction` and `vendor/bin/phpunit`. Other stacks and a service database are in [references/workflow-recipes.md](references/workflow-recipes.md).

## What makes a pipeline safe and fast
| Point | Do this | Why |
|---|---|---|
| Token rights | A top level `permissions` block with `contents: read`, widened per job only where needed | The default token can often write to the repository |
| Secrets | Read them from the secret store into `env` on the one step that needs them | A secret in a `run` line can land in the log |
| Fork pull requests | Use `pull_request`. Avoid `pull_request_target` with a checkout of the fork's code | It runs untrusted code with your secrets |
| Untrusted text | Pass titles, branch names and comment bodies through `env`, never straight into a `run` line | Script injection through a pull request title |
| Actions | Pin to a major version at least. Pin third party actions to a full commit | A moved tag can change what runs |
| Time | `timeout-minutes` on every job | A hung job burns hours of build minutes |
| Stale runs | A `concurrency` group that cancels the older run on the same branch | Saves minutes and gives faster feedback |
| Speed | Cache on the lockfile, run lint before tests, split slow suites into parallel jobs | A pipeline over ten minutes gets skipped |
| Flaky tests | Find the cause. Never add a blanket retry or `continue-on-error` | A check that can be ignored protects nothing |
| Deploy | Separate job, `needs` the tests, main branch only, protected environment | A person presses the button |

## The workflow check script
```
python scripts/workflow_check.py
python scripts/workflow_check.py .github/workflows/ci.yml --json
```
It reads every workflow file in `.github/workflows` (or the files you name) and prints pass, warn or fail for each point. It fails on a secret written into a `run` line, on `pull_request_target` combined with a checkout of the pull request head and on untrusted event text inside a `run` line. It warns on a missing `permissions` block, a job with no time limit, actions on a moving branch such as `@main`, `continue-on-error`, a plain install where a lockfile install belongs and no trigger for pull requests. It reads text only, runs nothing and needs only Python 3. Exit code 1 means at least one fail.

## When the pipeline is red
| Sign | Likely cause | Move |
|---|---|---|
| Passes locally, fails in the pipeline | A version difference, a missing setting or a file that is not committed | Compare runtime versions, then look for files in the ignore list that the build needs |
| Fails only sometimes | Test order, shared state, time, a real network call | Rerun once to confirm, then fix the test with `debug-and-fix` |
| Install step is slow | No cache or a cache key that changes every run | Key the cache on the lockfile hash |
| Works on the main branch, fails on pull requests from forks | Secrets are not given to forks, by design | Make the tests run without secrets, with fakes |
| Deploy job runs on every branch | Missing branch condition | Add `if: github.ref == 'refs/heads/main'` and the protected environment |

## Rules that matter
- The pipeline runs the project's own commands. No logic that exists only in the workflow file.
- A red check blocks the merge. Never mark a failing step as allowed to fail to get a change through.
- Never print, echo or paste a secret, and never commit one to make the pipeline pass.
- Nothing deploys, publishes or tags from the pipeline without a person's approval step.
- Changing branch rules, required checks or repository secrets is the person's action. You write down exactly what to set.
- Do not delete or switch off an existing workflow without asking. Offer to disable it by renaming so it can be restored.

## Output format
1. What the pipeline runs and when, in three lines.
2. The workflow file or the diff to it.
3. The script result, with every fail fixed and every remaining warn explained.
4. What the person must set by hand. Required check names, secrets by name, the protected environment.
5. How long a run takes, if you saw one, or not measured.
6. What was not checked.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`test-strategy` decides what the test step runs. `deploy-and-rollback` owns the deploy step and the way back. `git-workflow` for the branch and pull request habits the pipeline guards. `release-checklist` when a tag should trigger a release build.

## Limits
Say whether a run was seen on the host or the file was only written and checked locally. The script reads text and cannot prove that a workflow runs. Repository settings such as required checks and secrets could not be seen unless the person showed them.
