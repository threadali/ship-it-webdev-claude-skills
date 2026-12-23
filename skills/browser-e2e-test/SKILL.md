---
name: browser-e2e-test
description: Test a running website or web app in a real browser with Playwright, walking the flows a user depends on such as sign up, login, search, forms and checkout, with stable selectors, no fixed waits, screenshots at a phone and a desktop size, console and network errors collected, and a short report of what passed and what broke. Use when asked for end to end tests, E2E tests, browser tests, Playwright tests, UI tests or a smoke test, to check a page works after a change, to take screenshots of the app, to test a form or a user flow, or to fix a flaky browser test.
metadata:
  version: 1.0.0
---

# Browser end to end test

Unit tests cannot tell you that the button is hidden behind the cookie banner. Only a browser can. This skill drives the real app the way a person would and brings back evidence you can look at.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) checks its work. Start the app the way the owner would, do one real action and read a screenshot.

## Before you start (restate in four lines)
1. The app, how it starts and the address it runs on.
2. The flows that matter most. Default is sign in, the core job and anything that takes money or data.
3. A test account and test data. Never a real customer.
4. What is already installed. Playwright and its browsers, or nothing yet.

## The method
1. **Check the port once and start the app** the documented way. Note the process so you can stop it afterwards.
2. **Write each flow as a user story** with a start, the steps and what should be visible at the end.
3. **Find elements the way a user does.** By role and name, by label, by visible text. A test identifier where those are not unique. Never a styling class or a long path.
4. **Wait for conditions, never for time.** The heading is visible, the request finished, the address changed.
5. **Assert what the user would see.** The confirmation text, the new row, the changed total.
6. **Collect evidence.** A screenshot at the end of each flow at 390 and 1440 pixels wide. Console errors and failed requests during the run.
7. **Run it three times.** A test that passes once is not yet a test.
8. **Stop what you started.** The server, the browser, any watcher.

## Flows worth covering first
| Flow | Check |
|---|---|
| First visit | Page loads without console errors and the main action is visible without scrolling on a phone |
| Sign up and sign in | Wrong password is refused with a clear message. Right password lands on the expected page |
| Core job | The one thing users come for, start to finish |
| Forms | An empty submit shows errors beside the fields and keeps what was typed |
| Money | The total is right, the pay button cannot be used twice, the payment service is a fake |
| Access | A signed out visitor to a private address is sent to sign in |
| Not found | A made up address shows a helpful page |

## Selector order
| Prefer | Example |
|---|---|
| Role and name | The button named Save |
| Label | The field labelled Email |
| Visible text | The heading Order confirmed |
| Test identifier | `data-testid="order-total"` |
| Avoid | Styling classes, positions, generated identifiers |

If an element cannot be found by role or label, that is often an accessibility bug worth reporting.

## What a small script looks like
```
import { test, expect } from '@playwright/test';

test('visitor can send the contact form', async ({ page }) => {
  await page.goto('/contact');
  await page.getByLabel('Email').fill('test@example.com');
  await page.getByLabel('Message').fill('Hello');
  await page.getByRole('button', { name: 'Send' }).click();
  await expect(page.getByRole('heading', { name: 'Thanks' })).toBeVisible();
});
```

## Flaky browser tests
- A fixed wait is the usual cause. Replace it with a wait for the thing itself.
- Each test makes its own data and signs in by itself. Tests never rely on the one before.
- Animations, late loading fonts and cookie banners move things. Wait for them or switch them off in test mode.
- If it fails one time in ten, the app may have a real race. Look before you blame the test.

## Rules that matter
- Never run against production unless the owner asked for a read only smoke test there. Never create orders, accounts or messages on a live site.
- Never use real customer accounts or real payment details.
- Keep end to end tests few. Ten that always pass beat a hundred that sometimes do.
- Do not install anything without saying so. If Playwright is missing, give the install command and ask.
- A screenshot is evidence only if you looked at it. Read it and say what it shows.

## Output format
1. What was tested, on which address, at which sizes.
2. A table of flows with pass or fail and what was seen.
3. Console errors and failed requests.
4. Screenshots with one line on what each shows.
5. Bugs found, with steps to reproduce.
6. What was not covered.

## Related skills
`test-strategy` decides how many of these you need. `frontend-build` fixes what they find. `verify-before-done` uses one of these runs as its proof. `website-launch-checklist` for the checks on launch day.

## Limits
Say which browser and sizes ran, whether the data was fake, how many runs passed, and which flows were described but not run.
