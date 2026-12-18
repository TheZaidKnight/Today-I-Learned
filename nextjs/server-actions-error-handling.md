# Typed Error Handling in Next.js Server Actions

**Date:** 2026-12-18  
**Stack:** `nextjs` `typescript` `server-actions`

## Problem / Context
Throwing errors inside Next.js Server Actions gets stripped into generic production error messages for security, making it hard to surface validation errors or expected business failures to the client UI.

## Solution / Takeaway
Return a discriminated union result object instead of throwing for expected errors:

```ts
"use server";

export type ActionResult<T> =
  | { ok: true; data: T }
  | { ok: false; error: string };

export async function updateCustomerName(
  id: string,
  name: string
): Promise<ActionResult<{ id: string }>> {
  if (name.trim().length < 2) {
    return { ok: false, error: "Name must be at least 2 characters." };
  }

  // Perform DB update here...
  return { ok: true, data: { id } };
}
```

## Key Note
- Reserve `throw` strictly for unexpected crashes that should trigger `error.tsx`.
- Returning `{ ok: true | false }` gives end-to-end TypeScript narrowing in client components with `useActionState`.