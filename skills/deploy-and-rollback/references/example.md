# Worked example. A preflight that stops a deploy

The settings script was run on two sample files. A template with six expected settings, and a production settings file. The output is unedited. No value is printed, only names.

```
python scripts/env_check.py --example .env.example --env production.env
```
```
Expected settings   6 in .env.example
Settings found      5 in production.env
FAIL  Missing       SMTP_PASSWORD, SENTRY_DSN
WARN  Empty         STRIPE_SECRET_KEY
WARN  Not in the template  DEBUG. Add them to the template or remove them
Verdict  Not ready. Fix the FAIL lines before you deploy.
```

## How the skill reads it
| Line | Meaning | Move |
|---|---|---|
| Missing `SMTP_PASSWORD` | The app will start and every email will fail without anyone noticing | Add it in the host's secret store |
| Missing `SENTRY_DSN` | Errors will not be reported after the deploy, in the very hour they matter most | Add it |
| Empty `STRIPE_SECRET_KEY` | Checkout will fail on the first payment | Set the live key. The person does this, the value is never pasted into the chat |
| `DEBUG` not in the template | A debug switch in production can show stack traces to visitors | Confirm it is off or remove it, then add the name to the template |

## The preflight table that goes in the report
| Check | State |
|---|---|
| The build | Commit `4c1d2aa` built and passed |
| Settings | **No. Two missing, one empty** |
| Secrets | In the host's store |
| Migrations | One additive column, rehearsed on a copy |
| Backup | Taken 09:40, restore tried last week |
| Rollback | Previous release can be redeployed in one step |

**Verdict.** No deploy. One no means no. Fix the settings, run the script again, then ask for the yes.

## The steps once it is green
| # | Step | Way back |
|---|---|---|
| 1 | Back up the database | none needed |
| 2 | Run the additive migration | Leave the column. It harms nothing |
| 3 | Deploy commit `4c1d2aa` | Redeploy the previous release |
| 4 | Smoke test. Home page, sign in, one test booking, one test email | Roll back if any fails |
| 5 | Watch errors and response time for an hour | Roll back if the error rate doubles for five minutes |
