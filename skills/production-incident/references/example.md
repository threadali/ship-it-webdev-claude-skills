# Worked example. An incident from first alert to review

At `14:22` the uptime check reports that checkout returns 502. Two customers have written in.

## First five minutes
| Question | Answer |
|---|---|
| What is broken and for whom | Checkout fails for about seven in ten customers. Browsing works |
| Severity | High. Money is being lost now |
| What changed | Release 2.8.0 went out at 14:05 |
| Fastest way to stop the harm | Roll back to 2.7.3. The release held no migration that changes data |

**Decision at `14:26`.** Roll back first, find the cause after. The person in charge says yes at `14:27`.

## Updates sent
> **14:28.** We know that checkout is failing for many customers since 14:05. We are rolling back the last update now. Browsing and existing orders are not affected. Next update at 14:45.

> **14:41.** Checkout is working again since 14:34. We are watching it and checking the orders placed during the fault. Next update at 16:00.

## Timeline
| Time | Event |
|---|---|
| 14:05 | Release 2.8.0 deployed |
| 14:20 | 5xx rate on `/api/checkout` passes 2 percent |
| 14:22 | Uptime alert, incident opened |
| 14:27 | Rollback approved |
| 14:34 | 2.7.3 live, test order succeeds, error rate back to zero |
| 15:10 | Cause found on staging |

## The review, two days later
**What happened.** Release 2.8.0 raised the timeout for the payment call but also cut the number of server workers in the same settings change. Under lunchtime traffic the slow payment calls used every worker, and new checkout requests were turned away.

**Impact.** 29 minutes. 41 failed checkouts. 17 of those customers ordered later, 24 did not. No data was lost and nobody was charged twice.

**What went well.** The alert fired within two minutes of the threshold. The rollback took seven minutes from the decision.

**What went badly.** It took 15 minutes from the first errors to the alert, because the threshold needs five minutes of data. The settings change was not in the release notes, so nobody looked there first.

| Fix | Owner | By |
|---|---|---|
| Load test the checkout path on staging before any change to workers or timeouts | Backend lead | Next release |
| Settings changes are listed in the release notes | Release manager | Now |
| A second alert on checkout success count, which reacts faster than the error rate | Whoever owns monitoring | This week |
| Email the 24 customers who did not come back | Support, after the owner's yes | Tomorrow |

Nobody is named as the cause. The process let a settings change through without a load check, and the process is what changes.
