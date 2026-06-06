from langgraph.graph import (
    StateGraph,
    END
)

from state import AgentState

from agents.supervisor import (
    supervisor_node
)

from agents.planner import (
    planner_node
)

from agents.searcher import (
    searcher_node
)

from agents.critic import (
    critic_node
)

from agents.writer import (
    writer_node
)


def router(
    state: AgentState
):

    return state[
        "next_agent"
    ]


def build_graph():

    workflow = StateGraph(
        AgentState
    )

    # Nodes
    workflow.add_node(
        "supervisor",
        supervisor_node
    )

    workflow.add_node(
        "planner",
        planner_node
    )

    workflow.add_node(
        "searcher",
        searcher_node
    )

    workflow.add_node(
        "critic",
        critic_node
    )

    workflow.add_node(
        "writer",
        writer_node
    )

    # Entry Point
    workflow.set_entry_point(
        "supervisor"
    )

    # Supervisor Routing
    workflow.add_conditional_edges(
        "supervisor",
        router,
        {
            "planner": "planner",
            "searcher": "searcher",
            "critic": "critic",
            "writer": "writer",
            "FINISH": END
        }
    )

    # Agents → Supervisor
    workflow.add_edge(
        "planner",
        "supervisor"
    )

    workflow.add_edge(
        "searcher",
        "supervisor"
    )

    workflow.add_edge(
        "critic",
        "supervisor"
    )

    workflow.add_edge(
        "writer",
        "supervisor"
    )

    return workflow.compile()