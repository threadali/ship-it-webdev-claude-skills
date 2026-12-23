---
name: deploy-and-rollback
description: Deploy a website or web app to production safely and know how to undo it, with a preflight check of settings, secrets, migrations and backups, a written step order, a smoke test straight after, things to watch in the first hour and a rollback that is ready before you start. Includes a small script that compares the settings a project expects with the settings an environment has, by name only. Works for Vercel, Netlify, Cloudflare, a VPS, shared hosting, containers or any host. Use when asked to deploy, go to production, push live, set up a deploy process or the deploy step of a CI/CD pipeline, check environment variables, plan a rollback, or when a deploy failed.
metadata:
  version: 1.0.0
---

# Deploy and rollback

A deploy is safe when undoing it is boring. This skill prepares the way back first, then the way forward, then proves the live site works.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) puts client sites and its own apps live.

## Before you start (restate in five lines)
1. What is being deployed. The version or commit and what it changes.
2. Where. The host, the environment and how deploys happen there.
3. What it touches besides code. Database, settings, files, scheduled jobs, DNS, caches.
4. The way back today. Previous version available, last backup, who can press the button.
5. Who approved it and who is watching.

## The method
1. **Preflight.** Go through the table below. Any no stops the deploy.
2. **Write the steps in order** before running any of them, with the way back beside each.
3. **Get the yes.** A production deploy is outward facing. A person approves it.
4. **Back up** what cannot be rebuilt. The database, uploaded files.
5. **Deploy in the safe order.** Additive database changes, then code, then jobs and caches.
6. **Smoke test at once.** The list below, on the live address.
7. **Watch for an hour.** Error rate, response time, the logs, the first real orders or sign ups.
8. **Decide.** Healthy, or roll back. Do not debug a broken production for long while users suffer.
9. **Record it.** What went out, when, by whom, what happened.

## Preflight
| Check | Ready when |
|---|---|
| The build | The exact commit built and passed its tests |
| Settings | Every setting the code expects exists in the target environment. Run the script below |
| Secrets | In the host's secret store. None in the repository or the build log |
| Migrations | Rehearsed on a copy and safe beside the old code |
| Backup | Taken now, and a restore has been tried at least once |
| Rollback | The previous version can be restored in one step and someone knows the step |
| Dependencies | Outside services are up and their production keys are in place |
| Time | Low traffic, people available, not just before a weekend or a holiday |

## The settings script
```
python scripts/env_check.py --example .env.example --env production.env --git
```
It compares names only and never prints a value. It fails when an expected setting is missing or when the real settings file is tracked by git, and warns on empty or unexpected settings. Standard library only.

## Smoke test
| Check | How |
|---|---|
| The site answers | Home page returns 200 over HTTPS |
| The new version is live | A version string, a health endpoint or a changed element |
| Sign in works | With a test account |
| The core job works | One real action, start to finish |
| The changed feature works | Tried once by hand |
| Data is intact | A known record still looks right |
| Background work runs | A job is picked up, an email arrives in a test inbox |
| No new errors | The error log is quiet for five minutes |

## Rolling back
| Problem | Move |
|---|---|
| Bad code, database unchanged | Redeploy the previous version |
| Bad code, additive migration ran | Redeploy the previous version. The extra column harms nothing |
| Migration changed or removed data | Restore from the backup or run the tested reverse step. This is why such changes ship in separate releases |
| Bad setting | Put the old value back and restart |
| A feature misbehaves but the site is fine | Switch it off with its flag and fix forward |
| Cache or CDN serving a mix of versions | Purge, then check again |

Decide the rollback trigger before deploying. For example, error rate doubled for five minutes or checkout failing.

## The deploy step of a pipeline
The test and build part of the pipeline belongs to `ci-pipeline`. The deploy step adds these rules.
- Every merge runs lint, tests and a build. A red run blocks the merge.
- The same built package goes to staging and then production. Never rebuild between them.
- Production deploys need a manual approval step.
- Staging looks like production. Same versions, same kind of database, fake outside services.
- Deploys are repeatable from a script or a config file, not from memory.

## Rules that matter
- Never deploy what was not tested as that exact commit.
- Never deploy without a way back you have tried.
- Never read out, print or paste secret values. Compare names.
- Never change a production database by hand without a backup and a written statement.
- No deploy, DNS change or purchase happens without a person's yes.
- If the smoke test fails, roll back first and investigate second.

## Output format
1. What is going out and where.
2. The preflight table, filled in.
3. The numbered steps with the way back for each.
4. The smoke test results.
5. The rollback trigger and plan.
6. What needs approval, and after the deploy, the record of what happened.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`release-checklist` decides what goes out. `ci-pipeline` for the tests and the build that run before it. `monitoring-and-logging` for the watch after it. `database-migration` for the data steps. `website-launch-checklist` for a first launch or a redesign. `production-incident` when the deploy has already hurt users.

## Limits
Say which steps you ran and which you only planned, which environment you could see, and that the health of the live system after the first checks was not watched unless someone did.
