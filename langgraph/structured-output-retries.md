# Reliable Structured Outputs in LangGraph Nodes

**Date:** 2026-12-18  
**Stack:** `langgraph` `python` `pydantic` `llm`

## Problem / Context
Parsing raw JSON from LLM text responses with `json.loads()` frequently breaks when the model wraps output in markdown fences or omits a field.

## Solution / Takeaway
Bind a Pydantic schema directly to the model with `.with_structured_output()` inside your LangGraph node and return only the updated state key:

```python
from typing import TypedDict
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI

class RiskAssessment(BaseModel):
    risk_score: int = Field(..., ge=1, le=10)
    summary: str

class AgentState(TypedDict):
    document_text: str
    assessment: RiskAssessment | None

llm = ChatOpenAI(model="gpt-4o-mini").with_structured_output(RiskAssessment)

def assess_risk_node(state: AgentState) -> dict:
    result = llm.invoke(f"Assess risks in:\n{state['document_text']}")
    return {"assessment": result}
```

## Key Note
- LangGraph merges returned dicts into the existing state, so nodes only need to return the keys they modify.
- Pair `.with_structured_output()` with a fallback conditional edge if validation errors occur on smaller open-weight models.