---
name: backend-build
description: Build or fix a server side feature such as an API endpoint, a form handler, a webhook, a background job or a login flow so it is correct under real use, with input validation at the edge, a permission check on every record, clear errors, safe retries, queries that do not multiply, secrets kept out of code and logs that explain what happened. Works with Node, Python, PHP, Ruby, Go or any web framework such as Express, Django, FastAPI, Laravel or Rails. Use when asked to build an endpoint, a backend, a server action, a webhook or a job, to add auth, or to fix a server bug or a slow request.
metadata:
  version: 1.0.0
---

# Backend build

Server code fails in the cases nobody typed into the demo. The same request twice, a missing field, another customer's identifier, a timeout halfway through. This skill builds each handler in the same order so those cases are covered every time.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) builds the server side of its own web apps.

## Before you start (restate in four lines)
1. What the handler does, who calls it and what it returns.
2. The contract or the screen it serves.
3. The data it reads and writes, and any outside service it calls.
4. The framework and the patterns already in the codebase for routes, validation and errors.

## The method (the order inside every handler)
1. **Authenticate.** Who is calling. Reject early with 401.
2. **Validate the input** against a schema at the edge. Types, lengths, ranges, allowed values. Reject with a list of what is wrong.
3. **Authorise on the record.** This caller may act on this exact row. Check it in the query itself where you can.
4. **Do the work** in the service or model layer, not in the route. Keep the route thin.
5. **Make it safe to repeat.** A retried request must not charge, send or create twice.
6. **Keep related writes together** in one transaction. Send email and call outside services after the commit.
7. **Return one clear shape** with the right status code.
8. **Log the event**, not the payload. Who, what, which record, how long, the result.
9. **Test the edges** before the happy path looks finished.

## Cases to cover every time
| Case | What must happen |
|---|---|
| Not signed in | 401 and nothing else revealed |
| Signed in as someone else | 403 or 404. Never another customer's data |
| Missing or wrong field | 422 with the field names |
| Sent twice | Second call returns the first result or a clear conflict |
| Record already changed | No silent overwrite. Detect it and say so |
| Outside service slow or down | Time out, fail clearly, do not hang the request |
| Very large input | Rejected at a stated limit |
| Empty result | An empty list with 200, not an error |

## Data access
- Use parameters for every query. Never build SQL by joining strings.
- Fetch related rows in one query, not one per row. Count the queries for a list of 50.
- Select the columns you need. Paginate every list.
- Add the index a new filter or sort needs in the same change.
- Wrap outside calls with a timeout and a limited retry with growing gaps.
- Work that takes longer than a person will wait goes to a background job that can be retried safely.

## Secrets and settings
- Settings come from the environment. The repository holds a template with names only.
- Never log tokens, passwords, card data or full request bodies.
- Passwords are hashed with a slow, salted algorithm from the framework. Never your own.
- Sessions and tokens expire and can be revoked.

## Rules that matter
- Never trust the client. Prices, roles, identifiers and totals are recomputed on the server.
- Error replies help the caller and reveal no stack trace, query or path.
- No handler ships with only a happy path test.
- A change to the shape of a reply is a contract change and is agreed first.
- Uploaded files are checked for type and size and stored outside the web root.
- Rate limit anything that sends messages, checks passwords or costs money.

## Output format
1. What was built, the route or job name and how to call it.
2. The cases covered from the table, with the test for each.
3. Queries per request for the main path.
4. New settings needed, by name only.
5. What is faked.
6. Risks and open questions.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`api-contract` comes first. `database-migration` for schema changes. `test-strategy` for the tests. `pull-request-review` before merge. A full security review belongs to the Locked Down set.

## Limits
Say what you ran and against which database. Say that load, real traffic and the live outside services were not exercised unless they were.
