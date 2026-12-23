# Worked example. A handover note when work stops mid way

**The situation.** A developer has to stop on Thursday evening with the reschedule feature half built. Someone else picks it up on Monday.

## The note

**State in one line.** Customers can open the reschedule link and see free slots. Moving the booking is built on the server and not yet wired to the page.

| Done and committed | Check that proves it |
|---|---|
| Unique rule so one slot cannot be booked twice | `tests/test_slots.py` passes |
| Reschedule token on every booking | Migration `0042` runs both ways |
| `GET /api/v1/reschedule/{token}` | 6 tests pass |
| `POST /api/v1/reschedule/{token}` | 9 tests pass |
| Reschedule page, loading and slot list | Seen in a browser at phone and desktop size |

**In progress.** `web/src/pages/Reschedule.tsx` on branch `feature/reschedule`. The confirm button calls a fake. The real call is written in `web/src/api.ts` as `moveBooking()` and is not used yet. Nothing is uncommitted.

**Next, in order.**
1. Wire the confirm button to `moveBooking()` and handle 409 with the "just taken" message.
2. Add the link to the confirmation and reminder emails in `bookings/emails.py`.
3. One browser test of the whole flow in `e2e/reschedule.spec.ts`.

**To resume.**
```
git checkout feature/reschedule
python manage.py migrate
python manage.py runserver
npm --prefix web run dev
```
Then open `http://localhost:5173/reschedule/demo-token`. The seed data creates a booking with that token.

**Stand ins.** The mailer is a fake in development. No real email has been sent by this feature.

**Open questions for the owner.**
| Question | Recommended |
|---|---|
| May a customer pick a different staff member when theirs is full? | No for the first version |
| What should the page say after the third move? | Show the phone number |

**Traps.** The reminder job computes times with the salon time zone. Do not use the server's local time anywhere in this feature. Tests inject the clock, so never call the system time directly.

**Where things are.** Spec in `docs/features/reschedule.md`. API contract in `docs/api/reschedule.md`. Settings are listed by name in `.env.example`. No new setting was added.
