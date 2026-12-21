# Routing Workflows Dynamically with LangGraph Conditional Edges

**Date:** 2026-12-21  
**Stack:** `langgraph` `python` `ai-agents`

## Problem / Context
Linear chains cannot branch or loop when an LLM output fails validation or requires a tool call before finishing.

## Solution / Takeaway
Add a router function that inspects the shared state and returns the name of the next node, then wire it with `add_conditional_edges`:

```python
from typing import Literal, TypedDict
from langgraph.graph import END, START, StateGraph

class State(TypedDict):
    score: int
    retries: int

def route_after_check(state: State) -> Literal["retry", "done"]:
    if state["score"] < 7 and state["retries"] < 2:
        return "retry"
    return "done"

builder = StateGraph(State)
builder.add_node("draft", lambda s: {"score": 8, "retries": s["retries"]})
builder.add_node("retry", lambda s: {"retries": s["retries"] + 1})

builder.add_edge(START, "draft")
builder.add_conditional_edges(
    "draft",
    route_after_check,
    {"retry": "retry", "done": END},
)
builder.add_edge("retry", "draft")

graph = builder.compile()
```

## Key Note
- Always include a retry counter or max-steps guard in your state so a cyclic graph cannot get stuck in an infinite loop.