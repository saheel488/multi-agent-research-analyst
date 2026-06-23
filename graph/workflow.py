from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from agents.research_agent import research_agent
from agents.news_agent import news_agent
from agents.finance_agent import finance_agent


class AgentState(TypedDict):
    query: str
    research: str
    news: str
    finance: str
    final_report: str


# -------------------------
# NODES
# -------------------------

def research_node(state: AgentState):

    print("🔍 Research Agent Started")

    result = research_agent(
        state["query"]
    )

    print("✅ Research Agent Completed")

    return {
        "research": result
    }


def news_node(state: AgentState):

    print("📰 News Agent Started")

    result = news_agent(
        state["query"]
    )

    print("✅ News Agent Completed")

    return {
        "news": result
    }


def finance_node(state: AgentState):

    print("💰 Finance Agent Started")

    result = finance_agent(
        state["query"]
    )

    print("✅ Finance Agent Completed")

    return {
        "finance": result
    }


def writer_node(state: AgentState):

    print("✍️ Writer Agent Started")

    report = f"""
# MULTI AGENT REPORT

## RESEARCH

{state.get("research", "")}

---

## NEWS

{state.get("news", "")}

---

## FINANCE

{state.get("finance", "")}
"""

    print("✅ Writer Agent Completed")

    return {
        "final_report": report
    }


# -------------------------
# GRAPH
# -------------------------

graph = StateGraph(AgentState)

graph.add_node(
    "research",
    research_node
)

graph.add_node(
    "news",
    news_node
)

graph.add_node(
    "finance",
    finance_node
)

graph.add_node(
    "writer",
    writer_node
)


# -------------------------
# PARALLEL BRANCHING
# -------------------------

graph.add_edge(
    START,
    "research"
)

graph.add_edge(
    START,
    "news"
)

graph.add_edge(
    START,
    "finance"
)


# -------------------------
# MERGE TO WRITER
# -------------------------

graph.add_edge(
    "research",
    "writer"
)

graph.add_edge(
    "news",
    "writer"
)

graph.add_edge(
    "finance",
    "writer"
)

graph.add_edge(
    "writer",
    END
)

workflow = graph.compile()