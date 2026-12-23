---
name: monitoring-and-logging
description: Set up monitoring, logging and alerts for a live website or web app so you hear about a problem before a customer tells you, with an uptime check on the pages that earn money, a health endpoint, error tracking with releases, structured logs with a request ID and no personal data, a few alerts on symptoms that each name what to do, and expiry watches for the domain and the certificate. Includes a small script that summarises a web server access log into error rate, failing paths and slow paths. Use when asked to add monitoring, uptime checks, error tracking, logging, alerts or a health check, to set up Sentry or a similar tool, to read or analyse server logs or an access log, to find out why nobody noticed an outage, or to cut down noisy alerts.
metadata:
  version: 1.0.0
---

# Monitoring and logging

A site without monitoring is checked by its customers. This skill sets up the smallest watch that catches real trouble. One uptime check, one place where errors land, logs you can search by request and a handful of alerts that each mean something.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) watches client sites and its own apps after launch. Alert on what the visitor feels, and give every alert a first move.

## Before you start (restate in four lines)
1. What the site must do to earn its keep. The pages and actions that cost money when they break.
2. What is watched today. Uptime checks, error tracking, logs, who gets told and how.
3. The host and the stack, since they decide where logs live and what can be installed.
4. Who answers an alert and at what hours. An alert nobody reads is noise.

## The method
1. **List the three to five things that must work.** Home page, sign in, checkout, the contact form, the API another system depends on.
2. **Add an outside uptime check** for each, from a service that runs elsewhere, every one to five minutes. Check for a 200 and a piece of text that only appears when the page is healthy.
3. **Add a health endpoint** that proves the app can reach what it needs. See the next section.
4. **Send errors to one place.** An error tracker on the server and in the browser, tagged with the release and the environment, with personal data scrubbed.
5. **Make the logs useful** with the table below. One line per event, a request ID on every line, levels used honestly.
6. **Pick the alerts.** Few, on symptoms, each with a threshold, a time window, an owner and a first move. Use the alert table.
7. **Watch the slow killers.** Certificate expiry, domain expiry, disk space, the backup job, the scheduled jobs.
8. **Test it.** Break something on purpose in staging, or call a test error route, and confirm the alert arrives where a person will see it.
9. **Write it down.** Where the dashboards are, what each alert means, the first move, who to call. This is the runbook page that `project-handover` asks for.

## A health endpoint that tells the truth
- `/healthz` returns 200 with a short body when the process is up. The load balancer and the uptime check use it.
- `/readyz` also checks what the app needs, such as the database with a `SELECT 1`, the cache and the queue. It returns 503 with the name of the failing part.
- Each check has a short timeout so the endpoint itself cannot hang.
- It returns the release version, so a deploy can be confirmed from outside.
- It returns no secrets, no connection strings and no stack traces. Keep it cheap, since it is called every minute.

## What to log
| Log this | Never log this |
|---|---|
| One line per request with method, path, status, duration and request ID | Passwords, tokens, API keys, session IDs, full card numbers |
| Every error with the stack, the request ID and the release | Full request bodies of forms that hold personal data |
| Sign in, sign out, failed sign in, password reset, permission denied | Email addresses or phone numbers where a user ID will do |
| Calls to outside services with the service, the result and the duration | Query strings that carry tokens or reset links |
| Start and end of every background job with its result | The same error ten thousand times. Sample or count it |

Write logs as structured lines, JSON where the stack allows, to standard output. Let the host collect them. Use `error` for something a person must look at, `warn` for something odd that was handled, `info` for normal events and `debug` only outside production. Pass the request ID to every service you call so one search shows the whole story.

## Alerts worth having
| Alert | Fires when | First move |
|---|---|---|
| Site down | The uptime check fails from two places for two checks in a row | Open the site, check the host status page, check the last deploy |
| Error rate | 5xx responses are over 2 percent of requests for five minutes | Read the newest error in the tracker, roll back if a deploy just went out |
| Slow responses | The 95th percentile is over twice its normal value for ten minutes | Check the database and the outside services before the code |
| Key flow broken | No successful checkout or sign up in a window where there always is one | Try the flow by hand |
| Job stuck | A scheduled job has not reported success in twice its interval | Read its last log lines, run it by hand if safe |
| Certificate or domain | Expiry is under 21 days away | Renew, or fix the renewal that failed |
| Disk | Free space is under 15 percent | Find what grew. Usually logs, uploads or backups |

The numbers are starting points. Set each one from a week of the site's own normal, and remove any alert that fired three times without anybody needing to act.

## The access log script
```
python scripts/log_summary.py access.log
python scripts/log_summary.py access.log --top 5 --json
```
It reads a web server access log in the common or combined format used by nginx, Apache and Caddy. It prints the number of requests, the share of each status class, the error rate, the paths that return the most 5xx and 404 responses, the busiest minute and, when the log holds a response time as the last field, the slowest paths. It counts visitors but never prints an IP address, and it strips query strings so tokens do not reach the screen. Python 3 only, nothing to install.

Read the result like this. A 5xx rate over one percent needs a look today. One path with most of the 5xx is a bug. 5xx spread over every path is the server or the database. A wave of 404 on old addresses after a launch is a missing redirect, which belongs to `website-launch-checklist`.

## Rules that matter
- Alert on symptoms a visitor feels. Causes such as CPU belong on a dashboard, not on a phone.
- Every alert has an owner and a first move, or it is deleted.
- Never log secrets or more personal data than the job needs. Scrub before sending to any outside tool.
- Signing up for a paid monitoring service, or installing an agent on a server, waits for the person's yes. Say what the free tier covers.
- Do not switch off an existing alert or delete logs without asking. Offer to mute it for a set time instead.
- Monitoring that was never tested is not monitoring. Trigger each alert once.

## Output format
1. What must work, as a short list.
2. What is watched now and what was added, in a table of check, tool, threshold and who is told.
3. The health endpoint and the logging changes, as code or a diff.
4. The log summary and what it shows, if a log was supplied.
5. The alert test result for each alert, seen or not tested.
6. What the person must do by hand. Accounts, payment, phone numbers for alerts.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`production-incident` when an alert is firing now. `deploy-and-rollback` for the watch in the first hour after a deploy. `debug-and-fix` to find the cause behind an error. `project-handover` for the runbook. `backend-build` for the logging inside a handler.

## Limits
Say which checks you saw fire and which are only configured. You cannot see inside a third party dashboard unless the person shares it. A log summary covers only the file you were given and the time it spans.
