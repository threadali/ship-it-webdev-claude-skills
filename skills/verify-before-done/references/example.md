# Worked example. A done report with evidence

**The task.** Add a CSV export to the bookings page.

## What a weak report looks like
> Done. I added the export button and the endpoint. All tests pass.

Nobody opened the app. "All tests pass" does not say which tests, when, or on which commit.

## The report this skill produces
**Not fully done. The export works for staff. One criterion fails.**

| Claim | Proof |
|---|---|
| Tests pass | `pytest -q` run fresh at 16:12 on commit `e3f1a07`. 214 passed, 0 failed, 2 skipped (both skipped before this change) |
| The app starts | `python manage.py runserver` on a clean checkout, no errors in the console |
| The button is on the page | Screenshot `export-button-desktop.png` and `export-button-phone.png` |
| The file downloads and opens | Logged in as the test staff user, pressed Export, opened the file. 37 rows, same count as the page. Header row present |
| Dates use the salon time zone | Row 3 shows 14:30, the page shows 14:30 |
| A customer cannot download it | Requested the address as a customer account. Got 403 |
| Names with commas survive | **Fails.** "Smith, Jane" is split over two columns |

## What is still open
1. The comma bug above. The fix is to let the CSV library quote fields. Not started.
2. An export of more than 10,000 rows was not tried. The test data has 37.
3. The file was opened in one spreadsheet program only.

## What is a stand in
Nothing in this feature. The email service is a fake in this environment, but the export does not use it.

## How to check it yourself
Start with `python manage.py runserver`, open `http://localhost:8000/bookings`, log in as the test staff user from the readme and press Export.
