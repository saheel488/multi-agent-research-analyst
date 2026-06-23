from agents.finance_agent import finance_agent

print("FINANCE AGENT STARTED")

company = input("Enter company name: ")

result = finance_agent(company)

print(result)