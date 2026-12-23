# Worked example. A bug found at its cause

**The report.** "Some customers get their appointment reminder an hour late. Not all of them. It started about two weeks ago."

## Restated
1. Reminders that should go out 24 hours before an appointment arrive 23 hours before.
2. They should arrive 24 hours before, to the minute.
3. Production only, some bookings, for about two weeks.
4. No deploy touched reminders in that period. The clocks changed to summer time two weeks ago.

## How the search went
| Step | What was done | What it showed |
|---|---|---|
| Reproduce | Took five late reminders and five on time ones from the log | Every late one was for a booking made before the clock change |
| Narrow | Compared the stored `starts_at` of a late and an on time booking | Both are stored as local time with no zone |
| Hypothesis | The reminder job turns stored local time into UTC with the offset of the day the booking was made, not of the appointment date | It explains why only bookings made across the clock change are wrong |
| Test | A unit test that books 29 March 10:00 on 20 March and asks for the reminder time | Expected 28 March 09:00 local, which is 24 real hours before. Got 10:00. The test fails |

## The cause, in one sentence
`reminder_time()` adds a fixed offset taken from the day the booking was made, so any booking on the other side of a clock change is off by an hour.

## The fix
The function now converts with the salon's named time zone for the date of the appointment. The fixed offset is gone. The failing test passes, and so do two new ones for the autumn change and for a booking with no clock change between.

## Siblings
The same fixed offset was used in the "starts in one hour" text message. Fixed with its own test. The calendar export uses the time zone library and was already right.

## Not confirmed
The fix was not watched in production. Twelve reminders already queued with the wrong time need to be recalculated, and that data change is waiting for a yes.
