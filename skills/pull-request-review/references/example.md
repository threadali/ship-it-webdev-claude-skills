# Worked example. A review of a six line diff

**The request.** "Review this before I merge it." The diff adds a Flask endpoint that lets a logged in customer view one invoice.

```python
@app.route("/invoices/<invoice_id>")
@login_required
def invoice_detail(invoice_id):
    row = db.execute("SELECT * FROM invoices WHERE id = " + invoice_id).fetchone()
    return jsonify(dict(row))
```

## The review

**Verdict. Needs rework, do not merge.** Two must fix security holes. With either one a logged in customer can read other customers' invoices.

| Level | Where | What fails and how | Fix |
|---|---|---|---|
| Must fix | line 4 | SQL injection. The ID from the address is pasted into the SQL. Requesting `/invoices/0 OR 1=1` returns someone else's invoice, and a `UNION SELECT` can read other tables | Use a bound parameter, and declare the route as `<int:invoice_id>` |
| Must fix | line 4 | No owner check. Changing `/invoices/1001` to `/invoices/1002` shows another customer's invoice, even after the injection is fixed | Add `AND customer_id = ?` with the current user's ID. Return 404 when nothing comes back |
| Should fix | line 5 | A missing invoice crashes. `fetchone()` returns `None` and `dict(None)` raises, so the user sees a 500 | Check for an empty result and return 404 |
| Should fix | line 4 | `SELECT *` sends every column to the browser, including any internal notes or cost fields added later | Name the columns the page needs |
| Small note | whole change | No test | One test for the owner's invoice, one for someone else's, one for a missing ID |

## Questions the diff cannot answer
1. Does `login_required` also cover staff accounts, and should staff see every invoice?
2. Does any column in `invoices` hold data the customer should not see?
3. Is there a rate limit in front of this route?

## What was and was not done
The code was read. Nothing was run, and the rest of the codebase was not seen, so the table and column names in the fixes are taken from the diff.

## What makes this a good review
Each finding names the line, says how it fails with an input that proves it, and gives the fix. The two that block the merge come first. Style points are left out because a security hole is open.
