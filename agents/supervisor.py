import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from state import AgentState

load_dotenv()

USE_LLM_SUPERVISOR = (
    os.getenv(
        "USE_LLM_SUPERVISOR",
        "false"
    ).lower()
    == "true"
)

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    google_api_key=os.getenv(
        "GOOGLE_API_KEY"
    )
)
def rule_based_router(
    state: AgentState
):

    if state.get(
        "final_report"
    ):
        return "FINISH"

    if not state.get(
        "sub_tasks"
    ):
        return "planner"

    if not state.get(
        "search_results"
    ):
        return "searcher"

    if not state.get(
        "critique"
    ):
        return "critic"

    if (
        "REVISE"
        in state.get(
            "critique",
            ""
        )
        and state.get(
            "critique_iterations",
            0
        ) < 2
    ):
        return "searcher"

    return "writer"
def supervisor_node(
    state: AgentState
) -> dict:

    next_agent = rule_based_router(
        state
    )

    print(
        f"[SUPERVISOR] Routing to: {next_agent}"
    )

    return {
        "next_agent":
        next_agent
    }
