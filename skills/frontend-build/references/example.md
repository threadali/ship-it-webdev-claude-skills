# Worked example. A screen with every state

**The task.** The reschedule page from the `feature-spec` example. A customer opens a link and picks a new time. React here, and the same states apply in any framework.

## The states, listed before any code
| State | When | What the customer sees |
|---|---|---|
| Loading | The first request is in flight | The page frame with grey placeholder rows where the slots will be. No spinner alone on a blank page |
| Ready | Slots arrived | The current booking at the top, slots grouped by day as buttons |
| Empty | No free slots in 14 days | "No free times in the next two weeks" and the phone number as a link that dials |
| Too late | Inside the 24 hour cutoff | The booking, a short reason and the phone number. No picker |
| Saving | The customer confirmed | The confirm button is disabled and says "Moving your booking". The picked slot stays highlighted |
| Slot taken | The server answers 409 | "That time was just taken. Please pick another." The list reloads and focus moves to the message |
| Error | Network or server fault | "We could not load this. Check your connection and try again", with a retry button. What was picked is kept |
| Done | The move succeeded | The new time, large, and "we have sent you a new confirmation" |
| Not found | Unknown or cancelled booking | A plain message and a link to the booking page |

## The part of the code that carries the states
```tsx
if (query.isPending) return <SlotSkeleton />;
if (query.isError) return <LoadError onRetry={query.refetch} />;
const { booking, slots } = query.data;
if (!booking.can_reschedule) return <TooLate booking={booking} phone={SALON_PHONE} />;
if (slots.length === 0) return <NoSlots phone={SALON_PHONE} />;

return (
  <form onSubmit={confirm} aria-busy={move.isPending}>
    <CurrentBooking booking={booking} />
    {move.error?.code === "slot_taken" && (
      <p role="alert" ref={alertRef}>That time was just taken. Please pick another.</p>
    )}
    <SlotPicker slots={slots} value={picked} onChange={setPicked} />
    <button type="submit" disabled={!picked || move.isPending}>
      {move.isPending ? "Moving your booking" : "Confirm new time"}
    </button>
    {!picked && <p id="why-disabled">Pick a time to continue.</p>}
  </form>
);
```

## Checked in a browser
| Check | Result |
|---|---|
| 360 pixels wide | Slots wrap to two per row, the confirm button stays in view |
| 1440 pixels wide | Content is held to a readable width in the centre |
| Keyboard only | Tab reaches every slot, arrow keys move inside a day, Enter confirms |
| Screen reader | Slots are read as "Monday 16 March, 1:30 pm". The 409 message is announced |
| Slow network | The skeleton shows, then the slots. Nothing jumps when they arrive |
| Each state above | Forced once through a fake API and seen |

## Not checked
Real devices. The phone size was a browser window, not a phone.
