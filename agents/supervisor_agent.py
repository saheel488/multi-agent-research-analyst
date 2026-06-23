from agents.gemini_client import model
from agents.research_agent import research_agent
from agents.news_agent import news_agent
from agents.finance_agent import finance_agent


def supervisor_agent(query):

    routing_prompt = f"""
You are a routing agent.

User Query:
{query}

Return ONLY one word:

research
news
finance
all
"""

    route = model.generate_content(routing_prompt).text.strip().lower()

    print(f"Selected Route: {route}")

    if route == "research":
        return research_agent(query)

    elif route == "news":
        return news_agent(query)

    elif route == "finance":
        return finance_agent(query)

    else:
        research_result = research_agent(query)
        news_result = news_agent(query)
        finance_result = finance_agent(query)

        final_report = f"""
====================================
MULTI AGENT RESEARCH REPORT
====================================

RESEARCH ANALYSIS
-----------------
{research_result}

NEWS ANALYSIS
-------------
{news_result}

FINANCIAL ANALYSIS
------------------
{finance_result}
"""

        return final_report