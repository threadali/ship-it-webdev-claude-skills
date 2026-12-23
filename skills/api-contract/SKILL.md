---
name: api-contract
description: Design a REST or JSON API before it is built, with resources and URLs, request and response shapes, status codes, one error format, pagination, filtering, auth, idempotency and versioning, written as a contract (OpenAPI or a plain table) that frontend and backend can build against at the same time. Use when asked to design an API or endpoints, write an OpenAPI or Swagger spec, review an API design, agree a contract between frontend and backend or between two services, plan webhooks, or fix an API that is inconsistent or hard to use.
metadata:
  version: 1.0.0
---

# API contract

When the two sides of an app agree on the data first, they can build at the same time and meet in the middle. This skill writes that agreement so it is consistent, hard to misuse and safe to change later.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) builds web apps where the screens and the server are built side by side.

## Before you start (restate in four lines)
1. Who calls the API. Your own frontend, a mobile app, partners, the public.
2. The things it manages and what callers need to do with them.
3. What exists already. Current endpoints, naming habits, the auth in use.
4. What must not break. Live clients and how long old versions must work.

## The method
1. **List the screens or jobs first.** For each, write what data it needs in one request. An API shaped by its callers needs fewer calls.
2. **Name the resources** as plural nouns. Orders, invoices, members. Actions that are not plain create, read, update or delete become a sub resource such as `POST /orders/42/refunds`.
3. **Write each endpoint** with method, path, who may call it, the request body, the response body and every status code it can return.
4. **Fix the shared rules once** using the table below and apply them to every endpoint.
5. **Write two examples per endpoint.** One success and one failure, with real looking values.
6. **Walk through the screens again** against the contract. Anything a screen needs that takes three calls is a design smell.
7. **Mark what is breaking** if this changes an existing API, and plan the version or the overlap period.

## Rules every endpoint shares
| Topic | Rule |
|---|---|
| Naming | One case style for fields everywhere. Dates in ISO 8601 with a time zone. Money as whole minor units plus a currency code |
| Identifiers | Opaque strings. Never expose a row count through the identifier when that matters |
| Success codes | 200 read or update, 201 created with the new resource, 204 nothing to return |
| Client errors | 400 malformed, 401 not signed in, 403 not allowed, 404 not found, 409 conflict, 422 failed validation, 429 too many requests |
| Error body | One shape for all. A stable code, a plain message, and for validation a list of fields with what is wrong |
| Lists | Always paginated, with a stated default and a maximum page size. Cursor paging for data that changes often |
| Filtering and sorting | Named query parameters with an allow list. Never a free form query passed to the database |
| Writes that may repeat | An idempotency key on create and payment calls so a retry does not happen twice |
| Partial update | PATCH changes only the fields sent. PUT replaces the whole thing. Pick one per resource |
| Auth | Stated per endpoint. Every read and write checks that this caller may touch this record, not only that they are signed in |
| Versioning | In the path or a header, chosen once. Adding a field is safe. Removing or renaming one is breaking |
| Limits | Rate limit and maximum body size stated, with the header that reports what is left |

## Webhooks, when you send them
- Sign every payload and document how to verify the signature.
- Include an event identifier so receivers can ignore repeats.
- Retry with growing gaps and say for how long.
- Send identifiers and let the receiver fetch details when the data is sensitive.

## Rules that matter
- The contract is the source of truth. Code that disagrees with it is a bug on one side or the other, and the fix is agreed, not silent.
- Never return a field the caller is not allowed to see and hope the screen hides it.
- Never put secrets, tokens or personal data in a URL.
- Error messages help the caller fix the request and never reveal stack traces, queries or file paths.
- No endpoint ships without the failure example.

## Output format
1. Overview. Callers, auth and the shared rules chosen.
2. Endpoint table with method, path, purpose, who may call and status codes.
3. Per endpoint. Request and response shapes with one success and one failure example.
4. The error format with the list of error codes.
5. Breaking changes and the migration plan, if any.
6. The same contract as an OpenAPI file when the project uses one.
7. Open questions with the recommended answer.

## Worked example
A full worked example with the input and the finished output is in [references/example.md](references/example.md). Read it before you write your first answer with this skill and match its level of detail.

## Related skills
`backend-build` builds to the contract. `frontend-build` builds the screens against a fake of it. `test-strategy` adds the contract checks. `architecture-decision` for bigger choices such as REST or GraphQL.

## Limits
Say whether you read the existing endpoints or worked from a description. Say that real traffic, payload sizes and client behaviour were not measured unless they were supplied.
