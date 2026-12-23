# Worked example. Cleaning up a function without changing what it does

**The request.** "`calculate_total()` is 180 lines and nobody dares touch it. Clean it up."

## Step 1. Pin what it does today
Before any change, tests record the current behaviour, including the odd parts.

| Case | Input | Output today | Note |
|---|---|---|---|
| Plain order | Two items, no discount | 59.98 | |
| Percentage code | 10 percent off | 53.98 | |
| Fixed code larger than the total | 100 off a 59.98 order | 0.00 | Never negative |
| Free shipping threshold | Subtotal exactly 50.00 | Shipping 4.95 | The threshold is "more than", not "at least". Looks like a bug |
| Two codes | Percentage and fixed | Fixed is applied first | Order matters and nobody wrote it down |

Eleven tests in all. They pass against the old code. The case that looks like a bug is pinned as it is and reported, not fixed.

## Step 2. Small moves, one commit each
| # | Move | Tests | Commit |
|---|---|---|---|
| 1 | Extract `subtotal(items)` | 11 pass | `refactor(pricing): extract subtotal` |
| 2 | Extract `apply_discounts(subtotal, codes)` | 11 pass | `refactor(pricing): extract discounts` |
| 3 | Extract `shipping_for(subtotal, country)` | 11 pass | `refactor(pricing): extract shipping` |
| 4 | Replace the three nested conditions on country with a lookup table | 11 pass | `refactor(pricing): shipping rates as a table` |
| 5 | Rename `x`, `tmp2` and `flag` to what they hold | 11 pass | `refactor(pricing): clearer names` |

After move 4 one test failed. The lookup table had dropped a special case for one country. The move was reverted, the case was added to the table and the move was made again. That is the tests doing their job.

## Step 3. Report
> `calculate_total()` is now 24 lines that call three small functions. Behaviour is unchanged, shown by 11 tests that passed before and after every step.
>
> **Found and not changed.** Free shipping starts above 50.00, not at 50.00. An order of exactly 50.00 pays shipping. If that is a bug, it is a one line fix with its own commit, and the pinned test changes with it. Your call.
>
> **Not done.** Money is still held as a float. Moving to whole cents is a behaviour change and should be its own task.

## What kept it safe
No commit mixed a structure change with a behaviour change. Each commit can be reverted alone. Nothing was "improved" along the way.
