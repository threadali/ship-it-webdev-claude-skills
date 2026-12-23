# Worked example. From merged work to a release

The version script was run on a small test repository whose last tag was `v1.4.2` with six commits since. The output is unedited.

```
Last release        v1.4.2
Current version     1.4.2
Commits since then  6
Breaking changes    0
New features        2
Fixes               2
Other changes       2
Guessed from words  1 commits do not use the type prefix (feat, fix and so on), so check them by hand
Suggested version   1.5.0
Why                 New features and nothing breaking, so the middle number goes up.

Draft changelog entry. Rewrite each line for the people who use the product.

## [1.5.0] - 2026-12-23

### Added
- Export bookings as CSV (b7be45d)
- Let customers reschedule from the confirmation email (90e3a4f)

### Fixed
- Keep typed text after a validation error (a5718eb)
- Stop double charge when the pay button is clicked twice (2a07b73)

### Changed
- Add runbook for the nightly backup (1d1922e)
- Update footer links (50a2b09)
```

## What the skill does with it
The draft is written for developers. The entry is rewritten for the people who use the product, and the internal line is left out.

```
## [1.5.0] - 2026-12-23

### New
- Customers can move their own appointment from the link in the confirmation email, up to 24 hours before.
- Staff can download the bookings list as a CSV file.

### Fixed
- Clicking Pay twice no longer charges the card twice.
- Forms keep what you typed when a field has an error.

### Changed
- The footer links to the new terms page.
```

## Go or no go
| Check | State |
|---|---|
| Tests pass on the exact commit | Yes, run 14:02 |
| The app was started and the two new features were used | Yes, with screenshots |
| Migrations rehearsed on a copy | Yes, one additive column |
| Rollback | Redeploy 1.4.2. The new column harms nothing |
| Double charge fix checked against the payment test mode | **No. Not checked** |

**Verdict.** No go. One line is open. The double charge fix has only been unit tested, and it touches money. Check it in the payment provider's test mode, then run this table again.

Nothing was tagged or pushed. The tag waits for a go and for the person's yes.
