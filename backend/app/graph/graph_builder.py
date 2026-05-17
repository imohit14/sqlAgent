from langgraph.graph import StateGraph
from app.graph.state import AgentState

from app.agents.sql_generator import run_sql_generator
from app.agents.validator_agent import run_validator
from app.agents.formatter_agent import run_formatter


def build_graph():
    graph = StateGraph(AgentState)

    # Nodes
    graph.add_node("sql_gen", run_sql_generator)
    graph.add_node("validate", run_validator)
    graph.add_node("execute", run_formatter)

    # Entry
    graph.set_entry_point("sql_gen")

    # Flow
    graph.add_edge("sql_gen", "validate")

    graph.add_conditional_edges(
        "validate",
        lambda state: "execute" if state["validated"] else "sql_gen"
    )

    graph.add_edge("execute", "__end__")

    return graph.compile()