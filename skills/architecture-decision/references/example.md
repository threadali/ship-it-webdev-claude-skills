# Worked example. A decision record

The question was "where should we host the new booking app, it is Django with PostgreSQL and we are two developers".

## Decision 7. Host the booking app on a managed platform

**Status.** Proposed, waiting for the owner's yes.

**Context.** A Django app with PostgreSQL, a background worker for emails and about 2,000 bookings a month. Two developers, nobody on call at night. The salon loses bookings when the site is down, so backups and easy rollback matter more than the lowest price.

**Needs, in order.**
1. Managed PostgreSQL with daily backups and point in time restore.
2. A deploy that is one command, with a one step rollback.
3. A worker process and scheduled jobs.
4. A region close to the customers.
5. A monthly cost the business can predict.

| Need | Managed platform | Own virtual server | Serverless functions |
|---|---|---|---|
| Managed database and backups | Built in | We run and test it ourselves | Separate database service needed |
| Deploy and rollback | Built in | We script it | Built in |
| Worker and scheduled jobs | Supported | Supported | Awkward for a long running worker |
| Fit with Django | Direct | Direct | Needs an adapter and has cold starts |
| Upkeep per month | About an hour | Four hours or more for patches and monitoring | About an hour |
| Cost | Middle | Lowest | Low at this traffic, harder to predict |

**Decision.** The managed platform. It meets every need without work that two developers do not have time for.

**What we give up.** A higher monthly bill than a virtual server and less control over the machine.

**What would change this.** Traffic above ten times today's, a monthly bill above the agreed limit, or a legal need to keep data in a country the platform does not serve.

**Revisit.** In six months, with the real bills and the incident log.

**Not checked.** Prices were not looked up for this record. The owner should confirm current pricing for the two finalists before saying yes.
