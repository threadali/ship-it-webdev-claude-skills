# Worked example. One endpoint, built in the order the skill sets

**The task.** `POST /api/v1/reschedule/{token}` moves a booking to a new slot. The contract is the one in the `api-contract` example. The stack is FastAPI with SQLAlchemy, and the same order holds in any framework.

```python
@router.post("/api/v1/reschedule/{token}")
def move_booking(token: str, body: MoveRequest, db: Session = Depends(get_db),
                 clock: Clock = Depends(get_clock), mailer: Mailer = Depends(get_mailer)):
    # 1. Validate the input at the edge. MoveRequest already rejected a bad date with 422.
    if not TOKEN_RE.fullmatch(token):
        raise ApiError(404, "booking_not_found")

    # 2. Find the record and check that the caller may act on it.
    #    The token is the permission here, so an unknown token and a wrong one look the same.
    booking = db.query(Booking).filter_by(reschedule_token=token).with_for_update().first()
    if booking is None:
        raise ApiError(404, "booking_not_found")
    if booking.status == "cancelled":
        raise ApiError(410, "booking_cancelled")

    # 3. Apply the business rules, each with its own error code.
    if booking.starts_at - clock.now() <= timedelta(hours=24):
        raise ApiError(422, "too_late")
    if booking.starts_at == body.starts_at:
        return {"booking": booking.public()}          # the same request twice gives the same answer
    if booking.moves >= 3:
        raise ApiError(422, "move_limit_reached")

    # 4. Change the data in one transaction. The database decides the race, not the code.
    booking.starts_at = body.starts_at
    booking.moves += 1
    try:
        db.commit()
    except IntegrityError:                             # unique (staff_id, starts_at)
        db.rollback()
        raise ApiError(409, "slot_taken")

    # 5. Side effects after the commit, through an adapter that is a fake in tests.
    mailer.send_confirmation(booking.id)

    # 6. Log what happened with IDs, never the token or the email address.
    log.info("booking_moved", extra={"booking_id": booking.id, "moves": booking.moves})
    return {"booking": booking.public()}
```

## What each numbered step guards against
| Step | Without it |
|---|---|
| 1 | Bad input reaches the database and fails in a confusing place |
| 2 | One customer can act on another customer's booking |
| 3 | Rules live in the page only and are bypassed with one request |
| 4 | Two requests at the same moment both win and the slot is double booked |
| 5 | An email goes out for a change that was rolled back |
| 6 | Nobody can tell later what happened, or the log leaks personal data |

## The tests that go with it
A valid move, an unknown token, a cancelled booking, exactly 24 hours before, the same slot twice, the fourth move, and two moves to one slot at the same time against a real database. The mailer fake proves that one confirmation is sent on success and none on any error.
