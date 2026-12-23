# Example. A pull request review

One request to the `pull-request-review` skill in Claude Code, run on 23 December 2026. The skill was called by name and given a six line diff with no repository behind it. Everything under the heading The answer is what came back, unedited. Its closing line offers a feature of the tester's own Claude setup and does not come from the skill.

## The request

````
/ship-it-webdev:pull-request-review Review this pull request before I merge it. It adds an endpoint so a logged in customer can view one of their invoices in our Flask app.

```diff
+++ b/billing/views.py
@@ -0,0 +1,6 @@
+@app.route("/invoices/<invoice_id>")
+@login_required
+def invoice_detail(invoice_id):
+    row = db.execute("SELECT * FROM invoices WHERE id = " + invoice_id).fetchone()
+    return jsonify(dict(row))
+
```
````

## The answer

---

**Verdict: needs rework, don't merge.** The endpoint has two must-fix security holes. With either one, a logged-in customer can read other customers' invoices, and the first one can expose the whole database.

**What I take the change to do:** it adds `GET /invoices/<invoice_id>`. A logged-in user asks for an invoice by its ID and gets back that row from the `invoices` table as JSON.

## Findings

| Level | Where | What fails and how | Fix |
|---|---|---|---|
| **Must fix** | `billing/views.py` line 4 | **SQL injection.** The ID from the address is pasted straight into the SQL. A logged-in user who requests `/invoices/0 OR 1=1` gets someone else's invoice. A `UNION SELECT` lets them read other tables, such as users or password hashes. | Use a bound parameter, like `db.execute("... WHERE id = ?", (invoice_id,))` (or `%s`, whichever your driver uses). Also declare the route as `<int:invoice_id>` so anything that isn't a number gets a 404 before reaching the database. |
| **Must fix** | `billing/views.py` line 4 | **No owner check.** The query looks up the invoice by ID alone. A customer who changes `/invoices/1001` to `/invoices/1002` reads another customer's invoice. This is true even after the injection is fixed. | Add the owner to the query: `WHERE id = ? AND customer_id = ?`, using the current user's ID. If nothing comes back, return 404 rather than 403, so the response doesn't reveal which invoice IDs exist. |
| **Should fix** | `billing/views.py` line 5 | **A missing invoice crashes the request.** When no row matches, `fetchone()` returns `None`, and `dict(None)` raises a `TypeError`. The user sees a 500 error instead of a 404. Once the owner check is in, every "not yours" request will take this path. | Check for an empty result and call `abort(404)` before building the JSON. |
| **Should fix** | `billing/views.py` lines 4–5 | **`SELECT *` sends every column to the browser.** If the table has, or later gets, internal columns (payment-provider IDs, internal notes, cost fields), they all go out. | Select only the fields the customer should see. |
| **Should fix** | (none in the diff) | **No tests.** Nothing proves the owner check works or keeps it working. | Add three tests: the owner gets 200, another customer gets 404, and an ID that isn't a number gets 404. The second one is the test that matters. |

## Questions
1. **Is this the whole file?** It's a new file with no imports. As it stands, `app`, `db`, `login_required` and `jsonify` are all undefined, so it would fail when it loads. If imports exist but weren't pasted, ignore this.
2. **Do other views use a blueprint?** This one uses `@app.route`. If the rest of the code registers routes on a blueprint (for example `billing_bp.route`), this one should too.
3. **Which column links an invoice to its customer?** The owner fix needs it. I've written `customer_id` as a placeholder.

## What I checked and what I didn't
- I only read the code. I didn't run it: the working folder isn't a git repo and has no project code, so I had no branch or tests to run and couldn't open the surrounding code (the database setup, how `login_required` works, the invoice table's columns).
- I reviewed all 6 lines of the diff and skipped nothing.
- Behaviour with real data and real traffic was not observed.

I can turn this into a shareable page for the author if that's useful.
