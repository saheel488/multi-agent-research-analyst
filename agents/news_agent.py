from agents.gemini_client import model
from tools.search import search_web


def news_agent(company_name):

    results = search_web(f"Latest news about {company_name}")

    context = ""

    for item in results:
        context += f"""
Title: {item.get('title')}
Content: {item.get('body')}
Link: {item.get('href')}

"""

    prompt = f"""
You are a news analyst.

Read the latest news and provide:

1. Major Updates
2. Key Announcements
3. Opportunities
4. Risks
5. Short Summary

News Data:

{context}
"""

    response = model.generate_content(prompt)

    return response.text