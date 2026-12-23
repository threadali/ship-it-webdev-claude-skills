---
name: production-incident
description: Handle a live production problem calmly, such as a site that is down, a checkout that fails, errors after a deploy, a hacked or defaced page or lost data, by judging the severity, stopping the harm first with a rollback or a switch off, keeping the people affected informed, recording a timeline and then writing a blameless review with fixes that stop it happening again. Use when the site is down, production is broken, users report errors, a deploy went wrong, an outage is in progress, or when asked for an incident plan, a status update, a post mortem or a root cause analysis.
metadata:
  version: 1.0.0
---

# Production incident

During an outage the instinct is to find the bug. The job is to stop the harm. This skill keeps those two apart. Restore service first with the safest move available, tell people what is happening, and find the cause once users are no longer suffering.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) responds when a client site or one of its own apps breaks.

## Before you start (restate in four lines)
1. What is broken, for whom, since when.
2. What changed recently. Deploy, settings, DNS, a certificate, an outside service, traffic.
3. What you can see. Logs, monitoring, the live site, the host's status page.
4. Who is involved. Who decides, who fixes, who tells the client or the users.

## The method
1. **Confirm it is real** and see it yourself. One request, one screenshot, one log line.
2. **Judge the severity** with the table and say it out loud.
3. **Name one person in charge.** They decide and communicate. Others fix.
4. **Start the timeline.** Time, what was seen, what was done. Keep adding to it.
5. **Stop the harm** with the first safe move from the list below. Do not wait for the cause.
6. **Tell the people affected** now and at a set interval, even when the update is "still working on it".
7. **Confirm recovery** from the outside, the way a user would.
8. **Then find the cause**, with the evidence saved during the incident.
9. **Write the review** within a few days and track its actions to done.

## Severity
| Level | Means | Response |
|---|---|---|
| 1 | Site down, money or data at risk, a security breach | Everyone needed, now. Updates every 30 minutes |
| 2 | A main feature broken for many, with no workaround | Fix today. Updates every hour or two |
| 3 | A feature degraded or broken for a few, with a workaround | Fix this week. One update |
| 4 | Cosmetic or rare | Normal queue |

When unsure between two levels, pick the higher. It is cheap to step down.

## Stop the harm first
| Situation | Safest first move |
|---|---|
| Started right after a deploy | Roll back to the previous version |
| Started after a settings or DNS change | Put the old value back |
| One feature is failing | Switch it off with its flag or hide the entry point |
| Overload | Add capacity, turn on caching, rate limit the heaviest caller |
| An outside service is down | Show a clear message, queue the work, switch to the fallback if one exists |
| Certificate or domain expired | Renew, then find out why the reminder was missed |
| Data being damaged right now | Stop the writer (the job, the endpoint, the import) before anything else |
| Signs of a break in | Take the affected part offline, keep the logs and disks as they are, rotate credentials, bring in whoever handles security and legal duties |

Roll back first and investigate second. A fix written in a hurry on a broken production system is the usual source of the second incident.

## What to tell people
A good update has four parts. What is affected in plain words. What users should do in the meantime. What is being done. When the next update comes. Give no guesses about the cause and no promised fix time you cannot keep. Send a final message when it is over.

## The review
| Section | Holds |
|---|---|
| Summary | What happened, how long, who was affected and how badly |
| Timeline | From first sign to full recovery, with times |
| Cause | The chain of events, asked "why" until you reach something that can be changed |
| What went well and badly | Detection, response, communication |
| Actions | Each with an owner and a date. At least one that makes the same incident harder to repeat and one that would have caught it sooner |

Blame the system, never a person. People acting sensibly with what they knew is the normal case. Ask what made the mistake easy.

## Rules that matter
- Do not change several things at once. You will not know which one helped.
- Do not destroy evidence. Copy logs before restarting, keep the bad build.
- Never restore over live data without a copy of its current state.
- Anything that deletes data, takes the site offline on purpose or informs customers gets a yes from the person in charge.
- Personal data exposed means legal duties with deadlines. Raise it at once.
- The incident is not over until recovery was seen from outside and the last update was sent.

## Output format
During the incident
1. Severity and the one line summary.
2. The safest next move and why.
3. The status update, ready to send.
4. The timeline so far.

After the incident
1. The review with the sections above.
2. The action list with owners and dates.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`deploy-and-rollback` for the rollback steps. `debug-and-fix` once service is restored. `database-migration` when data must be repaired. A break in belongs with the Locked Down security set.

## Limits
Say what you could see yourself and what you were told. Say that a cause stated during the incident is a working theory until the review confirms it.
