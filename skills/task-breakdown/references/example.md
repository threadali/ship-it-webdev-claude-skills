# Worked example. A task breakdown

The input is the spec "Reschedule a booking from the confirmation email" from the `feature-spec` example. The codebase is a Django app with a `Booking` model, an email service and a React booking page.

## The plan

| # | Task | Files | Depends on | Done when | Size |
|---|---|---|---|---|---|
| 1 | Prove two people cannot take the same slot. Add a unique constraint on staff and start time and a test with two concurrent saves | `bookings/models.py`, new migration, `tests/test_slots.py` | none | The second save raises an integrity error in the test | S |
| 2 | Add a random reschedule token to `Booking`, filled for existing rows | `bookings/models.py`, new migration | none | Every row has a token and the migration runs both ways | S |
| 3 | Endpoint that returns the booking and free slots for a token | `bookings/api.py`, `tests/test_reschedule_api.py` | 2 | Tests cover a valid token, an unknown token, a cancelled booking and the 24 hour cutoff | M |
| 4 | Endpoint that moves the booking | `bookings/api.py`, `bookings/services.py`, tests | 1, 3 | Tests cover success, slot taken, the cutoff and the limit of three moves | M |
| 5 | Reschedule page with picker, taken slot message and phone number fallback | `web/src/pages/Reschedule.tsx`, `web/src/api.ts` | 3 (contract only) | Each state is seen in a browser at phone and desktop size | M |
| 6 | Link in the confirmation and reminder emails, and a new confirmation after a move | `bookings/emails.py`, two templates | 2 | The fake mailer in the tests receives a link that opens the page | S |
| 7 | Show "moved by customer" with the time on the staff calendar | `web/src/pages/Calendar.tsx`, `bookings/api.py` | 4 | Seen in a browser after a move | S |
| 8 | Browser test of the whole flow | `e2e/reschedule.spec.ts` | 4, 5, 6 | The test passes three runs in a row | S |

## Order and parallel work
Task 1 goes first because it is the risky unknown. If the constraint cannot be added to the live table, the design changes. Tasks 2 and 1 can run side by side. Once the contract of task 3 is written, task 5 starts against a fake while tasks 3 and 4 are built. Tasks 6 and 7 touch different files and can run together.

## Sizes
S is under an hour, M is up to half a day. Nothing here is L. A task that grows past M is split before it continues.

## Not in the plan
Text message reminders and refunds, which the spec left out. The spec's limit of three moves is inside task 4.
