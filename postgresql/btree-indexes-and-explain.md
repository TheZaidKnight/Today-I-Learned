# Checking Whether PostgreSQL Actually Uses Your Index

**Date:** 2026-12-21  
**Stack:** `postgresql` `sql` `performance`

## Problem / Context
Adding a B-tree index does not automatically speed up a query if the planner still chooses a sequential scan (for example, on low-cardinality columns or wrapped functions like `LOWER(email)`).

## Solution / Takeaway
Run `EXPLAIN ANALYZE` on your query to verify whether Postgres uses an `Index Scan` or a `Seq Scan`:

```sql
CREATE INDEX idx_users_email ON users (email);

EXPLAIN ANALYZE
SELECT id, name
FROM users
WHERE email = 'dev@example.com';
```

## Key Note
- If you frequently query with `LOWER(email)`, create a functional index instead: `CREATE INDEX idx_users_lower_email ON users (LOWER(email));`.
- Keep indexes selective—every extra index slightly slows down `INSERT`, `UPDATE`, and `DELETE` operations.