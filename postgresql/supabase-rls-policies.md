# Avoiding Silent Denials in Multi-Tenant PostgreSQL RLS Policies

**Date:** 2026-12-18  
**Stack:** `postgresql` `supabase` `rls` `security`

## Problem / Context
Enabling Row-Level Security (RLS) on a table immediately blocks all queries until explicit policies exist. A common pitfall is writing a `SELECT` policy but forgetting `WITH CHECK` on `INSERT`/`UPDATE`, causing multi-tenant writes to fail unexpectedly.

## Solution / Takeaway
Pair `USING` (controls which existing rows are visible/modifiable) with `WITH CHECK` (validates new/updated row data):

```sql
ALTER TABLE customers ENABLE ROW LEVEL SECURITY;

-- Read only rows belonging to the user's organization
CREATE POLICY "org_read_customers"
ON customers
FOR SELECT
USING (org_id = auth.jwt() ->> 'org_id');

-- Enforce org_id on new inserts so users cannot spoof another tenant
CREATE POLICY "org_insert_customers"
ON customers
FOR INSERT
WITH CHECK (org_id = auth.jwt() ->> 'org_id');
```

## Key Note
- `USING` applies to existing rows (`SELECT`, `UPDATE`, `DELETE`); `WITH CHECK` applies to incoming row values (`INSERT`, `UPDATE`).
- If you add a new column or policy via SQL and Supabase's REST API returns stale schema errors, trigger a reload with `NOTIFY pgrst, 'reload schema';`.