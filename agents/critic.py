import json
import os
import time
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from state import AgentState

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0,
    google_api_key=os.getenv(
        "GOOGLE_API_KEY"
    )
)


SYSTEM_PROMPT = """
You are a research quality evaluator.

Evaluate the search results based on:

1. Relevance (0-10)
2. Coverage (0-10)
3. Factual Consistency (0-10)

Return ONLY JSON:

{
    "scores": {
        "relevance": N,
        "coverage": N,
        "consistency": N
    },
    "gaps": [
        "missing topic 1",
        "missing topic 2"
    ],
    "verdict": "APPROVE or REVISE",
    "reasoning": "brief explanation"
}
"""

def critic_node(
    state: AgentState
) -> dict:

    search_results = state[
        "search_results"
    ]

    iteration = state[
        "critique_iterations"
    ]

    try:

       

        for attempt in range(3):

            try:

                response = llm.invoke(...)

                break

            except Exception as e:

                if "RESOURCE_EXHAUSTED" in str(e):

                    wait_time = 60

                    print(
                        f"[WRITER] Rate limited. Waiting {wait_time}s..."
                    )

                    time.sleep(wait_time)

                else:
                    raise e

        content = (
            response.content
            .replace(
                "```json",
                ""
            )
            .replace(
                "```",
                ""
            )
            .strip()
        )

        critique = json.loads(
            content
        )

    except Exception as e:

        print(
            f"[CRITIC ERROR] {e}"
        )

        critique = {
            "verdict":
            "APPROVE",

            "reasoning":
            "Fallback due to parsing error.",

            "gaps":
            []
        }

    verdict = critique.get(
        "verdict",
        "APPROVE"
    )

    gaps = critique.get(
        "gaps",
        []
    )

    next_agent = "writer"

    updated_tasks = state[
        "sub_tasks"
    ]

    if (
        verdict == "REVISE"
        and iteration < 2
    ):

        updated_tasks += gaps

        next_agent = "searcher"

    iteration += 1

    print(
        f"[CRITIC] Verdict: {verdict}, iteration {iteration}"
    )

    return {
        "critique":
        json.dumps(
            critique,
            indent=2
        ),

        "critique_iterations":
        iteration,

        "sub_tasks":
        updated_tasks,

        "next_agent":
        next_agent
    }