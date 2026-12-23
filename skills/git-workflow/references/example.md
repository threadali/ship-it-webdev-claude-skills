# Worked example. Splitting a messy working tree

**The situation.** A day of work is uncommitted. `git status` shows eleven changed files that hold three different things. A fix for the price rounding bug, a new CSV export and a reformat of one old file by the editor.

## The moves
```
git status --short
git stash push -u -m "safety copy before splitting"
git stash apply
git add -p src/pricing.js tests/pricing.test.js
git diff --staged
npm test -- pricing
git commit -m "fix(pricing): round once at the end of the total"
git add src/export/ tests/export.test.js src/routes.js
git diff --staged
npm test
git commit -m "feat(export): download bookings as CSV"
git diff
git checkout -p src/legacy/report.js
```

## Why each step
| Step | Reason |
|---|---|
| Stash and apply | A safety copy exists before anything is split. Nothing is lost if a step goes wrong |
| `git add -p` | Picks hunks, so a file that holds two changes can go into two commits |
| `git diff --staged` before each commit | Read what is about to be committed, not what you think is |
| Tests before each commit | Every commit works alone, so a later bisect or revert is clean |
| `git checkout -p` at the end | The editor's reformat is thrown away one hunk at a time, after the person agreed it was not wanted |

## The result
```
a41c9e2 feat(export): download bookings as CSV
7d03b15 fix(pricing): round once at the end of the total
```

## The pull request text
> **Fix price rounding and add CSV export of bookings**
>
> Two commits that can be reviewed one at a time.
>
> 1. Totals were rounded per line and again at the end, so some orders were off by one cent. The total is now rounded once. Test added with the three orders from the bug report.
> 2. Staff can download the bookings list as CSV from the bookings page. Dates use the salon time zone.
>
> How to check. Run the tests, then open Bookings, press Export and open the file.
>
> Not in this change. The export does not include cancelled bookings yet.

The safety stash is dropped only after both commits are pushed and the person has said the reformat is not needed.
