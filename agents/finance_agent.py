from agents.gemini_client import model
from tools.search import search_web


def finance_agent(company_name):

    results = search_web(f"{company_name} revenue profit financial results stock performance")

    context = ""

    for item in results:
        context += f"""
Title: {item.get('title')}
Content: {item.get('body')}
Link: {item.get('href')}

"""

    prompt = f"""
You are a senior financial analyst.

Analyze the company and provide:

1. Revenue Performance
2. Profitability Analysis
3. Growth Opportunities
4. Financial Risks
5. Investment Outlook
6. Executive Summary

Financial Data:

{context}
"""

    response = model.generate_content(prompt)

    return response.text