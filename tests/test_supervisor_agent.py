from agents.supervisor_agent import supervisor_agent

print("SUPERVISOR AGENT STARTED")

query = input("Enter company/topic: ")

result = supervisor_agent(query)

print(result)