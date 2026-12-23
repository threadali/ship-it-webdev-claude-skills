# Worked example. An API contract

The request was "design the API for rescheduling a booking from an email link". The contract below is what frontend and backend both build against.

## Decisions that apply to every endpoint
| Point | Choice |
|---|---|
| Base path | `/api/v1` |
| Auth | The reschedule token in the path identifies one booking. No session needed |
| Times | ISO 8601 in UTC, with the salon time zone name sent beside them |
| Errors | One shape for every error, shown below |
| Retries | The move is safe to repeat. The same slot sent twice returns the same result |

## Endpoints
| Method and path | Does | Success | Errors |
|---|---|---|---|
| `GET /api/v1/reschedule/{token}` | Returns the booking and the free slots | 200 | 404 `booking_not_found`, 410 `booking_cancelled` |
| `POST /api/v1/reschedule/{token}` | Moves the booking to a slot | 200 | 404, 409 `slot_taken`, 410, 422 `too_late`, 422 `move_limit_reached`, 422 `validation_failed` |

## Shapes
```json
GET /api/v1/reschedule/9f2c7a41d0
200
{
  "booking": {
    "service": "Cut and colour",
    "staff": "Maya",
    "starts_at": "2026-03-14T10:00:00Z",
    "timezone": "Europe/London",
    "can_reschedule": true,
    "moves_left": 3
  },
  "slots": [
    {"starts_at": "2026-03-16T09:00:00Z"},
    {"starts_at": "2026-03-16T13:30:00Z"}
  ]
}
```
```json
POST /api/v1/reschedule/9f2c7a41d0
{"starts_at": "2026-03-16T13:30:00Z"}

200
{"booking": {"starts_at": "2026-03-16T13:30:00Z", "moves_left": 2}}

409
{
  "error": {
    "code": "slot_taken",
    "message": "That time was just taken. Please pick another.",
    "fields": {}
  }
}
```

## Notes for the builders
- `can_reschedule` is false inside the 24 hour cutoff. The page then shows the phone number, so the frontend never has to compute the rule.
- 409 is used only for the race on a slot. Rules the customer cannot fix by picking again are 422 with their own code.
- The token is 32 random characters. An unknown token and a malformed one both return 404 so nothing can be probed.
- Limit requests per token and per address, since the endpoint needs no login.

## Open question
Should a used token keep working after the appointment has passed? Recommended answer is no, return 410.
