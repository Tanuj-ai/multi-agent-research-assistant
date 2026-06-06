from typing import TypedDict, List, Annotated
import operator
from langchain_core.messages import BaseMessage


class AgentState(TypedDict):
    query: str

    # Conversation history
    messages: Annotated[
        List[BaseMessage],
        operator.add
    ]

    # Planner output
    sub_tasks: List[str]

    # Searcher output
    search_results: List[dict]

    # Critic output
    critique: str

    # Reflection count
    critique_iterations: int

    # Final report
    final_report: str

    # Routing information
    next_agent: str

    # Metadata
    metadata: dict