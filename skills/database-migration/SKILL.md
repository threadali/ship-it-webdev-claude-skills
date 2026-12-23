---
name: database-migration
description: Change a live database schema with zero downtime and no lost data, using expand then contract steps for renames and type changes, backfills in batches, indexes built without locking, a tested way back for every step and the right order between the migration and the code deploy. Works with PostgreSQL, MySQL, SQLite and the migration tools of Django, Rails, Laravel, Prisma, Drizzle, Alembic or plain SQL. Use when asked to add, rename, drop or change a column or table, write or review a migration, backfill data, add an index or constraint to a big table, or fix a migration that failed.
metadata:
  version: 1.0.0
---

# Database migration

Code can be rolled back in a minute. Data cannot. This skill treats every schema change as a small release of its own, with steps that old and new code can both live with and a way back that was actually tried.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) changes the databases behind its live web apps.

## Before you start (restate in five lines)
1. The change wanted, in plain words.
2. The database, its version and the migration tool.
3. The size of the tables involved and how busy they are.
4. How deploys work. Whether old and new code run side by side for a while.
5. The backup. When the last one ran and whether a restore has ever been tested.

## The method
1. **Classify the change** with the table below. Safe changes go in one step. The rest are split.
2. **Split risky changes into expand, move, contract.** Add the new shape beside the old. Write to both. Copy the old data across. Switch reads. Remove the old shape in a later release.
3. **Write the way back** for each step and run it on a copy. A migration that cannot be reversed needs a backup taken just before it and a yes from the owner.
4. **Backfill in batches** of a few thousand rows with a pause between, in a job that can stop and resume. Never one giant update.
5. **Rehearse on a copy** that is the size of production. Time it. Watch for locks.
6. **Order the deploy.** Additive schema first, then code. Code that stops using a column first, then the drop.
7. **Check after.** Row counts, null counts, a sample compared by hand, the app's main paths.

## Which changes are safe
| Change | Risk | How to do it |
|---|---|---|
| Add a nullable column | Safe | One step |
| Add a column with a default | Safe on current database versions, slow on old ones | Check the version. Otherwise add nullable, backfill, then set the default |
| Add a table | Safe | One step |
| Add an index | Locks writes on a big table | Build it concurrently or online, outside a transaction |
| Add NOT NULL | Fails if any row is empty, may scan the table | Backfill first, add a check that is validated separately, then the constraint |
| Add a foreign key or unique rule | Locks and may fail on old data | Clean the data first, add as not validated, then validate |
| Rename a column or table | Breaks running code | Expand and contract. Never a plain rename on a live system |
| Change a column type | May rewrite the whole table | New column, dual write, backfill, switch, drop |
| Drop a column or table | Cannot be undone | Stop reading and writing it, release, wait, back up, then drop |

## Expand and contract, step by step
1. Release 1 adds the new column. Code writes to old and new and still reads the old.
2. A backfill job copies old to new for existing rows.
3. Release 2 reads from the new column and still writes both.
4. Release 3 stops writing the old column.
5. Release 4 drops the old column, after a backup and after a stated waiting period.

Each release is safe to roll back to the one before it.

## Rules that matter
- A migration that has run anywhere shared is never edited. Write a new one.
- Schema changes and data changes live in separate migrations.
- No migration runs against production that has not run against a copy.
- Dropping data asks the owner twice. First to confirm, then to offer a soft delete (rename or archive and keep for a set time) where the system allows it. Prefer the soft delete.
- Set a lock timeout so a blocked migration fails fast and does not queue every request behind it.
- Long backfills run outside the deploy, with progress logged.

## Output format
1. The change and its class from the table.
2. The steps, each with the migration, the code change that goes with it and the release it belongs to.
3. The way back for each step and whether it was run.
4. The backfill plan with batch size and expected time.
5. What to check afterwards, with the queries.
6. What needs the owner. Backups, the window, the final drop.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`backend-build` for the code side. `deploy-and-rollback` for the release order. `release-checklist` before it goes out. `architecture-decision` when the change is really a redesign.

## Limits
Say whether you ran the migration and on what size of data. Lock behaviour differs by database and version, so name the version you assumed. Say plainly when timings are estimates.
