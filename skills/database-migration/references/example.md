# Worked example. Renaming a column on a live table

The request was "rename `users.fullname` to `display_name`". The table has 800,000 rows, the site is live and the app runs on several servers, so old and new code run side by side during every deploy.

A direct rename breaks the old code the moment it runs. The plan below uses expand then contract and ships as four releases.

| Release | Database | Code | Way back |
|---|---|---|---|
| 1. Expand | Add `display_name`, nullable, no default | Write to both columns. Read from `fullname` | Drop the new column |
| 2. Backfill | Copy `fullname` into `display_name` in batches | No change | Nothing to undo. The old column is untouched |
| 3. Switch | None | Read from `display_name`. Still write to both | Redeploy release 2 |
| 4. Contract | Stop writing `fullname`, then drop it in a later release | Remove every mention of `fullname` | Restore from backup, which is why this waits a full release |

## The statements
```sql
-- Release 1
ALTER TABLE users ADD COLUMN display_name text;

-- Release 2, repeated until no rows are left
UPDATE users SET display_name = fullname
WHERE id IN (
  SELECT id FROM users
  WHERE display_name IS NULL AND fullname IS NOT NULL
  ORDER BY id LIMIT 5000
);

-- Check before release 3. Must return 0
SELECT count(*) FROM users WHERE display_name IS DISTINCT FROM fullname;

-- Release 4, only after a full release with no reads of the old column
ALTER TABLE users DROP COLUMN fullname;
```

## Checks along the way
- Before release 1, search the whole codebase, the reports and any outside tool that reads the table for `fullname`.
- Each batch of the backfill runs in its own short transaction, with a pause between batches while the site is busy.
- The count check runs again just before release 4.
- The drop waits for the owner's yes, with a backup taken that day.

## What the owner is asked
Only one thing. "Release 4 removes the old column for good. A backup will be taken first. Go ahead?"
