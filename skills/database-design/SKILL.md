---
name: database-design
description: Design a database schema for a website or web app, or find out why a query is slow and fix it, with tables that match the real things in the business, primary and foreign keys, constraints that keep bad data out, the right column types for money, time and status, indexes chosen from the queries the app runs, and a query plan read before and after every fix. Works with PostgreSQL, MySQL, MariaDB and SQLite and with ORMs such as Prisma, Drizzle, Django, Rails, Laravel and SQLAlchemy. Use when asked to design a schema, a data model or tables, draw an ER diagram, choose between SQL and NoSQL or between one table and two, add an index, fix a slow query or an N+1 problem, read EXPLAIN output, or review a schema before it is built.
metadata:
  version: 1.0.0
---

# Database design

Code is easy to change next month. Data is not. A schema that lets bad rows in will collect them for years, and a missing index only shows once the table is big enough to hurt. This skill designs the tables from the questions the app must answer, and it fixes slow queries from the query plan and not from a hunch.

**Source.** Built from how the Rank Arrow team ([rankarrow.com](https://rankarrow.com)) models data for client sites and its own apps. The database guards the rules, and no index is added without a query that needs it.

## Before you start (restate in four lines)
1. The real things the app keeps track of, in the business's own words. Customers, orders, bookings, pages.
2. The questions the screens ask. Every list, every filter, every sort, every report.
3. The database and the ORM in use, and whether data already exists.
4. The size to expect in a year. Rows per table, in orders of ten.

## Designing a schema
1. **Name the things and how they relate.** One to many, many to many, one to one. Write it as a short list before any SQL.
2. **Give every table a primary key** that never changes and means nothing. A generated integer or a UUID. Business values such as an email or an order number get a unique constraint instead.
3. **Put each fact in one place.** If the customer name sits in two tables, one of them will be wrong. Copy a value on purpose only when it must be frozen, such as the price on an order line.
4. **Declare every relation as a foreign key** and decide what happens on delete. Restrict by default. Cascade only for rows that have no meaning alone.
5. **Let the database refuse bad data.** `NOT NULL` wherever a value is required, `UNIQUE` where duplicates would be a bug, `CHECK` for ranges and allowed values.
6. **Choose types with the table below.**
7. **List the queries, then choose the indexes.** One index per real access path. Foreign key columns used in joins almost always need one.
8. **Add the standard columns.** `created_at` and `updated_at` on every table. A `deleted_at` or a status column where rows must be restorable.
9. **Walk three real screens through the schema.** Write the query for each. If a screen needs five joins or cannot be answered, change the schema now.
10. **Hand the change to `database-migration`** when the database is already live.

## Column types that avoid the usual bugs
| Data | Use | Not |
|---|---|---|
| Money | Whole minor units in an integer, or a fixed decimal, plus a currency column | A float |
| A moment in time | A timestamp with time zone, stored in UTC | Local time in a text column |
| A calendar date | A date | A timestamp at midnight |
| A status | A short text column with a `CHECK`, or a lookup table | Free text, or magic numbers |
| Yes or no | A boolean that is `NOT NULL` with a default | A nullable boolean with three meanings |
| An email | Text with a unique index on the lower case value | A case sensitive unique |
| Flexible extras | A JSON column for data you never filter on | JSON for fields the app queries every day |
| A file | The path or key in a column, the file in storage | The file in the row |
| An ID shown in a URL | A UUID or a random public ID beside the internal key | A counter that lets visitors guess the next one |

## Schema smells
- A column named `data`, `info` or `misc`.
- Columns named `phone1`, `phone2`, `phone3`. That is a second table.
- A comma separated list in one column. That is a join table.
- One table with a `type` column and many columns that are empty for most types.
- A foreign key that is only a convention, with no constraint behind it.
- A `NULL` that means three things. Unknown, not applicable and not yet.
- Every column indexed, or none.

## Fixing a slow query
1. **Find the query**, not the page. Use the slow query log, the ORM's query log or the request trace. Count the queries per request first, since fifty fast ones are a different bug from one slow one.
2. **Reproduce it** with real sized data. A plan on a hundred rows says nothing about a million.
3. **Read the plan.** `EXPLAIN ANALYZE` in PostgreSQL, `EXPLAIN` or `EXPLAIN ANALYZE` in MySQL, `EXPLAIN QUERY PLAN` in SQLite. Note the time and the rows read against the rows returned.
4. **Match the sign to the fix** with the table below.
5. **Make one change** and read the plan again. Keep the before and after numbers.
6. **Check the cost.** Each index slows writes and takes space. Drop an index the new one replaces, after asking.
7. **Ship it safely.** On a big live table an index is built without locking, which is a job for `database-migration`.

| Sign in the plan or the log | Likely cause | Fix |
|---|---|---|
| A sequential or full table scan that returns few rows | No usable index for the filter | Index the filtered columns, most selective equality column first |
| The same query repeated once per row of a list | N+1 from lazy loading | Load the relation in one query. `include`, `select_related`, `prefetch_related`, `with`, `includes` |
| Index exists and is not used | A function or cast on the column, a leading wildcard, a type mismatch | Index the expression, or rewrite the filter so the bare column is compared |
| Sort step on many rows, then a limit | No index in the sort order | A composite index with the filter columns first and the sort column last |
| Deep pages get slower and slower | `OFFSET` reads and throws away every skipped row | Keyset pagination. Filter on the last seen sort value |
| Rows read is far above rows returned | Filtering after the join | Filter earlier, or index the join column on the bigger table |
| The estimate is far from the actual row count | Stale statistics | Run `ANALYZE` on the table |
| Fast alone, slow under load | Lock waits or too few connections | Shorten transactions, check for a long running write |

## A worked example
The orders page of a shop takes four seconds. The query behind it.

```sql
SELECT * FROM orders WHERE customer_id = 4821 ORDER BY created_at DESC LIMIT 20;
```

The plan before, as PostgreSQL prints it for a table of about 2.1 million rows, shortened for the page.

```
Limit  (actual time=3912.4..3912.5 rows=20)
  ->  Sort  (Sort Key: created_at DESC)
        ->  Seq Scan on orders  (actual rows=137 loops=1)
              Filter: (customer_id = 4821)
              Rows Removed by Filter: 2099863
```

Read it from the inside out. A sequential scan read 2.1 million rows to keep 137. The sign is a full scan that returns few rows, with a sort on top. One composite index serves both the filter and the sort.

```sql
CREATE INDEX CONCURRENTLY idx_orders_customer_created ON orders (customer_id, created_at DESC);
```

The plan after.

```
Limit  (actual time=0.05..0.09 rows=20)
  ->  Index Scan using idx_orders_customer_created on orders  (actual rows=20 loops=1)
        Index Cond: (customer_id = 4821)
```

The report says what was slow, the plan before and after with both times, the one index added and why its column order is filter first and sort second, and that the single column index on `customer_id` is now redundant and can be dropped once the person agrees.

## Rules that matter
- Never run a change against a live database without a backup and the person's yes. Design and explain freely, apply with care.
- No index without a query that needs it, and no claim of faster without the plan before and after.
- Keep rules in the database where it can enforce them. Application checks are a second line, not the only one.
- Never store passwords, card numbers or secrets in plain text. Passwords are hashed by the auth library, card data stays with the payment provider.
- Do not drop a table, a column or an index without asking. Offer to keep it unused for one release first.
- Follow the naming the project already uses. In a new project use lower case with underscores, plural table names and `<table>_id` for foreign keys.

## Output format
For a design. The list of things and relations, the tables as `CREATE TABLE` statements or the ORM's model code, the index list with the query each one serves, three example queries and the open questions. Add a Mermaid ER diagram when there are more than four tables.

For a slow query. The query, how it was found, the plan before with the time, the cause in one sentence, the one change, the plan after with the time, the write cost and what was not measured.

## Related skills
`database-migration` to apply any change to a live database. `api-contract` when the schema and the API are designed together. `backend-build` for the data access code. `architecture-decision` to choose the database itself. `test-strategy` for tests that run against a real database.

## Limits
Say whether you ran the query plan yourself or read one that was pasted, and on what size of data. A plan from a small development database does not predict production. The plans in the worked example are illustrative and shortened, so read them for the method and not for the numbers.
