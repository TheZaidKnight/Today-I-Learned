# Speeding Up Docker Builds with Proper Layer Ordering

**Date:** 2026-12-21  
**Stack:** `docker` `devops` `ci-cd`

## Problem / Context
Copying the entire project directory before installing dependencies invalidates the Docker build cache on every single code edit, forcing `npm ci` or `pip install` to re-run from scratch.

## Solution / Takeaway
Copy only the dependency manifest files first, install packages, and copy the rest of the source code afterward:

```dockerfile
FROM node:20-alpine
WORKDIR /app

# 1. Manifests change rarely -> cached layer
COPY package.json package-lock.json ./
RUN npm ci --omit=dev

# 2. Source code changes often -> fast rebuild
COPY . .
RUN npm run build

CMD ["npm", "start"]
```

## Key Note
- Pair this with a `.dockerignore` file (`node_modules`, `.git`, `.next`, `.env`) so local build artifacts do not bloat the build context or accidentally bust the cache.