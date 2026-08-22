import json
import asyncio
from fastapi import FastAPI, Query, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import Optional, List
from dotenv import load_dotenv

from agent import run_whitespace_agent
from database import get_recent_analyses
from tools import generate_signals_for_domain

load_dotenv()

app = FastAPI(
    title="AI Research Insights Dashboard API",
    description="Autonomous AI Agent identifying patent whitespace opportunities, signals, and competitor intelligence.",
    version="2.0.0"
)

# Enable CORS for Vite frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SearchRequest(BaseModel):
    query: str

DEFAULT_DOMAIN = "solid-state batteries"

@app.get("/api/health")
def health_check():
    return {"status": "healthy", "service": "AI Research Insights Dashboard API"}

@app.get("/api/metrics")
def get_dashboard_metrics(query: str = DEFAULT_DOMAIN):
    """
    Return top KPI metrics & competitor pulse data.
    """
    return {
        "kpi": {
            "signals_today": {"value": 48, "delta": "+14% vs yesterday", "trend": "up"},
            "high_priority_alerts": {"value": 7, "delta": "3 require R&D action", "trend": "alert"},
            "sources_monitored": {"value": 18, "delta": "All systems operational", "trend": "neutral"},
            "competitors_tracked": {"value": 12, "delta": "+2 new patents today", "trend": "up"}
        },
        "competitors": [
            {"name": "QuantumScape", "initials": "QS", "count": 14, "status": "active", "color": "#5EEAD4"},
            {"name": "Solid Power", "initials": "SP", "count": 9, "status": "active", "color": "#F0A63C"},
            {"name": "Tesla Battery", "initials": "TS", "count": 6, "status": "active", "color": "#E5654E"},
            {"name": "LG Energy Solution", "initials": "LG", "count": 4, "status": "active", "color": "#A6B1F0"},
            {"name": "Panasonic Energy", "initials": "PE", "count": 0, "status": "quiet", "color": "#8AA39B"}
        ]
    }

@app.get("/api/signals")
def get_signals(query: str = DEFAULT_DOMAIN, category: Optional[str] = None):
    """
    Fetch signal feed for a query domain, with optional category filtering (patents, papers, news, social).
    """
    signals = generate_signals_for_domain(query)
    if category and category.lower() != "all":
        cat_lower = category.lower()
        if cat_lower == "patents":
            cat_lower = "patent"
        elif cat_lower == "papers":
            cat_lower = "paper"
        signals = [s for s in signals if s.get("type") == cat_lower]
    return {"query": query, "count": len(signals), "signals": signals}

@app.post("/api/search")
def execute_search(req: SearchRequest):
    if not req.query or not req.query.strip():
        raise HTTPException(status_code=400, detail="Query keyword is required.")
    
    domain = req.query.strip()
    result = run_whitespace_agent(domain)
    return result

@app.get("/api/search/stream")
async def stream_search(query: str = Query(..., description="Technical domain or keyword")):
    """
    Server-Sent Events (SSE) streaming endpoint.
    Streams live status updates while the agent executes tool calls and returns final JSON payload.
    """
    domain = query.strip()
    if not domain:
        raise HTTPException(status_code=400, detail="Query parameter is required.")

    async def event_generator():
        step_queue = asyncio.Queue()

        def sync_progress_callback(msg: str):
            step_queue.put_nowait(msg)

        async def run_agent_task():
            loop = asyncio.get_event_loop()
            res = await loop.run_in_executor(None, run_whitespace_agent, domain, sync_progress_callback)
            await step_queue.put(res)

        agent_future = asyncio.create_task(run_agent_task())

        while True:
            try:
                item = await asyncio.wait_for(step_queue.get(), timeout=0.1)
                if isinstance(item, str):
                    payload = json.dumps({"status": item})
                    yield f"event: progress\ndata: {payload}\n\n"
                else:
                    payload = json.dumps(item)
                    yield f"event: result\ndata: {payload}\n\n"
                    break
            except asyncio.TimeoutError:
                if agent_future.done():
                    exc = agent_future.exception()
                    if exc:
                        yield f"event: error\ndata: {json.dumps({'error': str(exc)})}\n\n"
                        break

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )

@app.get("/api/history")
def get_history(limit: int = 10):
    return get_recent_analyses(limit=limit)

@app.get("/api/export")
def export_digest(query: str = DEFAULT_DOMAIN, format: str = "json"):
    """
    Export current filtered signal feed as JSON payload or plain text summary.
    """
    signals = generate_signals_for_domain(query)
    if format == "json":
        return Response(
            content=json.dumps({"query": query, "exported_at": "2026-08-22", "signals": signals}, indent=2),
            media_type="application/json",
            headers={"Content-Disposition": f"attachment; filename=digest_{query.replace(' ', '_')}.json"}
        )
    else:
        text = f"AI RESEARCH INSIGHTS DIGEST: {query.upper()}\n"
        text += f"Generated: 2026-08-22\n\n"
        for idx, s in enumerate(signals, 1):
            text += f"[{idx}] {s['type'].upper()} - {s['headline']}\n"
            text += f"Source: {s['source_name']} | Confidence: {s['confidence']}%\n"
            text += f"Summary: {s['summary']}\n"
            text += f"Why this matters: {s['why_this_matters']}\n"
            text += f"URL: {s['url']}\n"
            text += "-" * 60 + "\n"
        return Response(
            content=text,
            media_type="text/plain",
            headers={"Content-Disposition": f"attachment; filename=digest_{query.replace(' ', '_')}.txt"}
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
