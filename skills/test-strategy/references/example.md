# Worked example. A test plan by risk

**The feature.** Customers reschedule a booking from an email link. Django on the server, React in the browser, a payment provider and an email service outside.

## What can go wrong, and what it costs
| Risk | Cost if missed | Level that catches it cheapest |
|---|---|---|
| The 24 hour cutoff is off by one at the boundary | Angry customers, staff overruled | Unit |
| Clock changes move the cutoff by an hour | Same | Unit |
| Two people take the same slot | A double booking | Integration, against a real database |
| A token for one booking opens another | A privacy breach | Integration |
| The link in the email does not open the page | The feature is dead on arrival | End to end, one test |
| The picker breaks on a phone | Most customers use a phone | End to end at phone size |

## The plan
| Level | Tests | Runs |
|---|---|---|
| Unit | `can_reschedule()` at 24h exactly, one minute either side, across both clock changes, with zero moves left | On every save, under a second |
| Integration | The two endpoints with a valid token, an unknown token, a cancelled booking, a taken slot, two concurrent moves | On every pull request, with a real PostgreSQL |
| End to end | One happy path from the email link to the new confirmation, at phone size | On every pull request, about 30 seconds |
| By hand, once | The real email in a real inbox on a phone | Before release |

## Fakes
The email service is replaced by a fake that records what was sent. The payment provider is not touched by this feature. The clock is injected, so tests set the time and never wait.

## One unit test, written first
```python
def test_cutoff_is_exactly_24_hours(clock):
    booking = make_booking(starts_at=utc(2026, 3, 14, 10, 0))
    clock.set(utc(2026, 3, 13, 10, 0))
    assert not can_reschedule(booking)      # exactly 24h before is too late
    clock.set(utc(2026, 3, 13, 9, 59))
    assert can_reschedule(booking)          # one minute earlier is fine
```
It failed first, because the code used `<` where the rule needs `<=`. That failure is the proof the test can catch the bug.

## Not tested, on purpose
The calendar styling and the wording of the email. A person checks those by eye. Tests for them would break on every copy change and catch nothing that costs money.
