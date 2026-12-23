---
name: frontend-build
description: Build or fix a web page, screen or component so it is finished and not only good on the happy path, with loading, empty, error and success states, forms that validate and keep what was typed, layouts that hold from phone to wide desktop, keyboard and screen reader basics, and controls that say why when they cannot act. Works with React, Next.js, Vue, Svelte, Astro or plain HTML, CSS and JavaScript. Use when asked to build a page, a UI, a component, a form, a dashboard or a landing page, to make something responsive, to fix a layout or a broken screen, or to turn a design or screenshot into code.
metadata:
  version: 1.0.0
---

# Frontend build

A screen is done when it survives real people. Slow connections, empty accounts, long names, wrong input, a phone held in one hand. This skill builds the states and sizes that a quick build skips and that users hit on day one.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) builds client sites and the screens of its own products.

## Before you start (restate in four lines)
1. The screen and the one job the user came to do on it.
2. The reference. A design, a screenshot, an existing page to match.
3. The data it shows and where that comes from. Real endpoint, contract or a fake.
4. The stack and the component and style conventions already in the project.

## The method
1. **Read the reference in full** and the nearest existing screen in the codebase. Reuse its components, spacing and names.
2. **Write the plain structure first.** Real headings in order, real buttons and links, real form labels. It should make sense with styles off.
3. **Build every state** from the table below, not only the one in the design.
4. **Lay it out small first.** 360 pixels wide, then let it grow. Check 360, 768 and 1440.
5. **Wire the data** through one place per screen. Handle slow, failed and empty replies.
6. **Make it usable without a mouse.** Tab through it. Every control reachable, in a sensible order, with a visible focus ring.
7. **Look at it.** Run the app, take a screenshot at a small and a large size, compare with the reference and list the differences. Fix them before reporting.

## States every screen needs
| State | What good looks like |
|---|---|
| Loading | A skeleton in the shape of the content. Anything over a second shows progress |
| Empty | Says what belongs here and offers the first action |
| Error | Plain words, what went wrong, what to do next, a way to retry. What was typed is kept |
| Partial | Some data loaded and some failed. Show what you have |
| Success | Confirms the action happened. No silent saves |
| Disabled | The control is visibly off and says why |
| Long content | Long names, big numbers and many rows wrap, truncate or paginate without breaking the layout |
| No permission | Explains that access is missing. Never a blank page |

## Forms
| Part | Rule |
|---|---|
| Labels | Visible and tied to the field. Placeholder text is never the label |
| Input types | Email, phone and number fields open the right phone keyboard. Autofill hints set |
| Validation | When the user leaves the field, and again on submit. Never while typing |
| Errors | Beside the field, saying how to fix it. Focus moves to the first error |
| Submit | Shows it is working, cannot be sent twice, and keeps the input when the server says no |
| Destructive actions | Ask once, name the thing being removed, and offer undo where possible |

## Layout and speed basics
- Set width and height on images and reserve space for anything that loads late, so the page does not jump.
- Modern image formats, sized for the slot, lazy loaded below the first screen.
- Text stays readable at 200 percent zoom and nothing scrolls sideways at 320 pixels.
- Tap targets at least 44 pixels. Colour contrast at least 4.5 to 1 for body text.
- Search boxes wait for a pause in typing before they call the server, and stale replies are ignored.
- Motion respects the reduced motion setting.

## Rules that matter
- Semantic elements before ARIA. A button is a button, a link is a link.
- No information carried by colour alone.
- Labels in plain words. No internal names, codes or jargon on screen.
- Nothing the user is not allowed to see is sent to the browser and hidden with CSS.
- User supplied text is escaped. Never inject raw HTML from data.
- No new UI library when the project already has one.

## Output format
1. What was built and where to open it.
2. The states covered, as a checklist.
3. Screenshots or a description at the small and the large size, with differences from the reference.
4. Keyboard and screen reader checks done.
5. What is faked or not wired yet.
6. Open questions.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`api-contract` for the data shape. `browser-e2e-test` to prove the flow. `verify-before-done` before reporting. Visual design choices belong to the Pixel Perfect set and page speed work to the Fast Lane set.

## Limits
Say which browsers and sizes you checked, whether you used a real screen reader or only the markup rules, and what you could not see without real data.
