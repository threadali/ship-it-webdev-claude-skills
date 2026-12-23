# Worked example. A build in thin slices

**The task.** A booking site for a salon. Pick a service, pick a time, pay a deposit, get a confirmation email.

## Slice 0. The walking skeleton
Every step exists and works at the most basic level, with fakes behind adapters for the outside services.

| Step | In the skeleton | Fake behind an adapter |
|---|---|---|
| Pick a service | A plain list of three services from the database | none |
| Pick a time | Tomorrow's slots as buttons, no calendar | none |
| Pay the deposit | A "Pay" button that always succeeds | `FakePayments` returns a paid receipt |
| Confirmation | A page that says booked, and one line in the log | `FakeMailer` records the email |
| Staff view | A table of bookings | none |

**Check.** A browser run from the first page to the confirmation, and the booking appears in the staff table. **Commit.** `feat: walking skeleton of the booking flow`.

## The slices after it
| # | Slice | Check | Commit |
|---|---|---|---|
| 1 | Real availability. Slots come from staff hours minus existing bookings, and a taken slot cannot be booked twice | Integration test with two bookings for one slot | `feat(slots): real availability with a unique slot rule` |
| 2 | Calendar picker for 14 days, with empty and loading states | Seen in a browser at phone and desktop size | `feat(booking): calendar picker` |
| 3 | Real payments in test mode behind the same adapter | A test card pays, a declined card shows the error and keeps the slot for ten minutes | `feat(payments): deposit through the provider in test mode` |
| 4 | Real email behind the same adapter | The confirmation arrives in a test inbox | `feat(email): confirmation through the mail service` |
| 5 | Staff can cancel, with a restorable status and not a delete | Browser run as staff | `feat(staff): cancel a booking` |

## What the report after slice 2 says
> Slices 0 to 2 are done and committed. You can open the site, pick a service and a real free time, and see the booking in the staff table.
> **Still stand ins.** Payment always succeeds and no real email is sent.
> **Next.** Slice 3, real payments in test mode. I need the test key added to the settings by name `PAYMENTS_SECRET_KEY`. I will not ask for its value.

## Why this order
The riskiest unknown is the double booking rule, so it is slice 1. Payments come before email because a payment fault costs money and an email fault costs a phone call. After every slice the whole flow still works, so the owner can try it at any point.
