# Agent Rules — Today I Learned (TIL)

When the user says **"log a TIL about X"** (or asks to record/add a TIL):

1. **Create a concise Markdown note** in the matching topic folder (`nextjs/`, `fastapi/`, `postgresql/`, `langgraph/`, `devops/`, or a new lowercase folder if appropriate) using a descriptive `kebab-case.md` filename.
2. **Follow [`_template.md`](../_template.md)** strictly:
   - Start with a clear `# H1` title (used by the README indexer).
   - Fill in **Date** (`YYYY-MM-DD`), **Stack** tags, **Problem / Context**, **Solution / Takeaway** (with a concise code block), and **Key Note**.
3. **Rebuild the README index** by running:
   ```bash
   python scripts/build_readme.py
   ```
4. **Prepare a clean git commit message** summarizing the new TIL (e.g., `docs(fastapi): add TIL on streaming SSE responses`). Do not push unless the user asks.
