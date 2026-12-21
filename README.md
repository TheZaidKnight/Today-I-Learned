# Today I Learned

> Concise, practical engineering notes on Full-Stack Web & Agentic AI systems.

<!-- TIL:BADGE:START -->
![TIL Count](https://img.shields.io/badge/TILs-7-7aa2f7?style=flat-square&labelColor=1a1b26)
<!-- TIL:BADGE:END -->
![Next.js](https://img.shields.io/badge/Next.js-7dcfff?style=flat-square&logo=nextdotjs&logoColor=c0caf5&labelColor=1a1b26)
![FastAPI](https://img.shields.io/badge/FastAPI-9ece6a?style=flat-square&logo=fastapi&logoColor=1a1b26&labelColor=1a1b26)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-7aa2f7?style=flat-square&logo=postgresql&logoColor=1a1b26&labelColor=1a1b26)
![LangGraph](https://img.shields.io/badge/LangGraph-bb9af7?style=flat-square&logo=langchain&logoColor=1a1b26&labelColor=1a1b26)
![DevOps](https://img.shields.io/badge/DevOps-e0af68?style=flat-square&logo=docker&logoColor=1a1b26&labelColor=1a1b26)

A living knowledge base of bite-sized fixes, architecture patterns, debugging takeaways, and production lessons across **Next.js**, **FastAPI**, **PostgreSQL**, **LangGraph**, and **DevOps**.

---

## Topics

<!-- TIL:TOPICS:START -->
| Topic | Folder | Entries |
| :--- | :--- | :---: |
| [DevOps](#devops) | [`devops/`](devops/) | 1 |
| [FastAPI](#fastapi) | [`fastapi/`](fastapi/) | 0 |
| [LangGraph](#langgraph) | [`langgraph/`](langgraph/) | 2 |
| [Next.js](#nextjs) | [`nextjs/`](nextjs/) | 2 |
| [PostgreSQL](#postgresql) | [`postgresql/`](postgresql/) | 2 |
<!-- TIL:TOPICS:END -->

---

## Index

<!-- TIL:INDEX:START -->
### DevOps

- [Speeding Up Docker Builds with Proper Layer Ordering](devops/docker-layer-caching.md)

### FastAPI

_No TILs yet._

### LangGraph

- [Reliable Structured Outputs in LangGraph Nodes](langgraph/structured-output-retries.md)
- [Routing Workflows Dynamically with LangGraph Conditional Edges](langgraph/conditional-edges.md)

### Next.js

- [Keeping Client Bundles Small with Next.js Server & Client Components](nextjs/server-vs-client-components.md)
- [Typed Error Handling in Next.js Server Actions](nextjs/server-actions-error-handling.md)

### PostgreSQL

- [Avoiding Silent Denials in Multi-Tenant PostgreSQL RLS Policies](postgresql/supabase-rls-policies.md)
- [Checking Whether PostgreSQL Actually Uses Your Index](postgresql/btree-indexes-and-explain.md)
<!-- TIL:INDEX:END -->

---

## Usage

1. Copy [`_template.md`](_template.md) into the appropriate topic folder.
2. Write a short, focused note with an `# H1` title.
3. Run `python scripts/build_readme.py` (or push to `main` to let GitHub Actions update the index automatically).
