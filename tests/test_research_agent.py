from agents.research_agent import research_agent

print("RESEARCH AGENT STARTED")

query = input("Enter research topic: ")

result = research_agent(query)

print(result)