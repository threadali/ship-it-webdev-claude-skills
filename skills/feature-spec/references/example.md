# Worked example. A feature spec

The request, as it arrived from a salon owner.

> Customers keep calling to move their appointments. Can they do it themselves from the email?

The spec that the skill produces from it.

## Reschedule a booking from the confirmation email

**Problem.** Customers who need a different time have to phone during opening hours. Staff take about fifteen such calls a day, and customers who cannot get through do not show up.

**Users.** A customer with an upcoming booking. Front desk staff who see the calendar.

| In scope | Out of scope |
|---|---|
| A reschedule link in the confirmation and reminder emails | Cancelling with a refund |
| Choosing a new slot with the same service and staff member | Changing the service or the staff member |
| A new confirmation email and an updated calendar | Rescheduling by text message |
| A cutoff of 24 hours before the appointment | Group bookings |

**Stories.**

1. As a customer I can open the link in my email and pick a new time without logging in.
2. As front desk staff I can see that a booking was moved by the customer and when.

**Acceptance criteria.**

| # | Given | When | Then |
|---|---|---|---|
| 1 | A booking more than 24 hours away | The customer opens the link | They see free slots for the same service and staff member for the next 14 days |
| 2 | The customer picks a free slot | They confirm | The old slot is free, the new slot is taken, and a new confirmation email arrives within one minute |
| 3 | A booking less than 24 hours away | The customer opens the link | They see the salon phone number and no slot picker |
| 4 | Two customers pick the same slot | Both confirm | The first gets it. The second sees "that time was just taken" and the picker again |
| 5 | A link that was already used to move the booking | It is opened again | It shows the current booking, not the old one |
| 6 | A link for a cancelled booking | It is opened | It says the booking no longer exists and offers the booking page |

**Edge cases.** No free slots in 14 days shows the phone number. The link cannot be guessed, so it carries a random token and not the booking number. A customer may move a booking at most three times, then the link shows the phone number.

**Open questions.**

| Question | What it changes | Recommended |
|---|---|---|
| Is 24 hours the right cutoff? | Criteria 1 and 3 | Yes. It matches the cancellation policy on the site |
| May the customer pick another staff member if theirs is full? | Scope and the slot query | No for the first version |

**Defaults taken.** Times are shown in the salon's time zone. The email wording follows the existing confirmation email.
