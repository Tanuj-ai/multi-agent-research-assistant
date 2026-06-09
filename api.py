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

from contextlib import asynccontextmanager

research_graph = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global research_graph

    print(
        "[STARTUP] Building graph..."
    )

    research_graph = build_graph()

    yield

    print(
        "[SHUTDOWN] API stopped."
    )


app = FastAPI(
    title="Multi-Agent Research Assistant",
    version="1.0.0",
    lifespan=lifespan
)

from fastapi.responses import HTMLResponse


@app.get(
    "/",
    response_class=HTMLResponse
)
def home():

    return """
    <html>

    <head>
        <title>
            Multi-Agent Research Assistant
        </title>
    </head>

    <body>

        <h1>
            Multi-Agent Research Assistant
        </h1>

        <textarea
            id="query"
            rows="5"
            cols="60"
            placeholder="Enter your research query..."
        ></textarea>

        <br><br>

        <button onclick="research()">
            Research
        </button>

        <pre id="output"></pre>

        <script>

        async function research() {

            const query =
                document.getElementById(
                    "query"
                ).value;

            document.getElementById(
                "output"
            ).textContent =
                "Researching...";

            const response =
                await fetch(
                    "/research",
                    {
                        method: "POST",

                        headers: {
                            "Content-Type":
                            "application/json"
                        },

                        body: JSON.stringify(
                            { query }
                        )
                    }
                );

            const data =
                await response.json();

            document.getElementById(
                "output"
            ).textContent =
                data.report;
        }

        </script>

    </body>

    </html>
    """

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