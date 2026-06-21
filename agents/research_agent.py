from agents.gemini_client import model
from tools.search import search_web


def research_agent(query):

    results = search_web(query)

    context = ""

    for item in results:
        context += f"""
Title: {item.get('title')}
Content: {item.get('body')}
Link: {item.get('href')}

"""

    prompt = f"""
You are a professional research analyst.

Analyze the following information and provide a detailed report.

{context}
"""

    response = model.generate_content(prompt)

    return response.text