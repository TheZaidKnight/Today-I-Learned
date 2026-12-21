# Keeping Client Bundles Small with Next.js Server & Client Components

**Date:** 2026-12-21  
**Stack:** `nextjs` `react` `performance`

## Problem / Context
Adding `"use client"` at the top of a page or layout turns the entire subtree into a Client Component, shipping unnecessary JavaScript to the browser and preventing direct server-side data fetching inside nested components.

## Solution / Takeaway
Keep the shell as a Server Component, fetch data on the server, and pass only the interactive leaf component `"use client"`:

```tsx
// app/dashboard/page.tsx (Server Component by default)
import { getMetrics } from "@/lib/db";
import { FilterBar } from "./filter-bar";

export default async function DashboardPage() {
  const metrics = await getMetrics();

  return (
    <main>
      <h1>Dashboard</h1>
      <FilterBar initialCount="{metrics.length}"/>
    </main>
  );
}
```

```tsx
// app/dashboard/filter-bar.tsx
"use client";

import { useState } from "react";

export function FilterBar({ initialCount }: { initialCount: number }) {
  const [query, setQuery] = useState("");
  return (
    <input
      value={query}
      onChange={(e) => setQuery(e.target.value)}
      placeholder={`Filter ${initialCount} items...`}
    />
  );
}
```

## Key Note
- You can pass a Server Component as `children` into a Client Component (e.g., a modal or sidebar wrapper) without turning that child into a Client Component.