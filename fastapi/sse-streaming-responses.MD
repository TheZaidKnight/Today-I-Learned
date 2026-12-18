# Streaming LLM Tokens with FastAPI Server-Sent Events (SSE)

**Date:** 2026-12-18  
**Stack:** `fastapi` `python` `sse` `llm`

## Problem / Context
Standard REST endpoints block until an entire LLM response is generated, hurting perceived latency. SSE provides one-way HTTP streaming without the overhead of WebSockets.

## Solution / Takeaway
Use `StreamingResponse` with `text/event-stream` and format each chunk with the required `data: ` prefix and double newline `\n\n`:

```python
import asyncio
import json
from fastapi import FastAPI
from fastapi.responses import StreamingResponse

app = FastAPI()

async def token_generator():
    for token in ["Hello", " ", "from", " ", "FastAPI"]:
        payload = json.dumps({"token": token})
        yield f"data: {payload}\n\n"
        await asyncio.sleep(0.05)
    yield "data: [DONE]\n\n"

@app.get("/stream")
async def stream_response():
    return StreamingResponse(
        token_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",  # Disables Nginx proxy buffering
        },
    )
```

## Key Note
- Always include `X-Accel-Buffering: no` when deploying behind Nginx or similar reverse proxies so chunks flush immediately instead of buffering.
- Remember the trailing `\n\n` on every event—browsers silently ignore incomplete SSE frames.