from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import time

from graph import build_graph

app = FastAPI(
    title="Multi-Agent Research Assistant",
    version="1.0.0",
    description="Research assistant powered by LangGraph multi-agent workflows."
)

research_graph = None


class ResearchRequest(BaseModel):
    query: str

@app.on_event("startup")
async def startup_event():
    global research_graph
    research_graph = build_graph()

@app.get("/")
def home():
    return {
        "message": "Multi-Agent Research Assistant API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
        "version": "1.0.0"
    }


@app.post("/research")
def research(
    request: ResearchRequest
):

    try:

        start_time = time.time()

        initial_state = {
            "query": request.query,
            "messages": [],
            "sub_tasks": [],
            "search_results": [],
            "critique": "",
            "critique_iterations": 0,
            "final_report": "",
            "next_agent": "",
            "metadata": {}
        }

        result = build_graph().invoke(
    initial_state,
    config={
        "recursion_limit": 15
    }
)
        execution_time = round(
            time.time() - start_time,
            2
        )

        return {
            "report": result["final_report"],
            "sub_tasks": result["sub_tasks"],
            "sources": [
                source
                for search in result["search_results"]
                for source in search["sources"]
            ],
            "execution_time_seconds": execution_time
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


if __name__ == "__main__":

    import uvicorn

    uvicorn.run(
        "api:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )