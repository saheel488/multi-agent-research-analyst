from agents.news_agent import news_agent

print("NEWS AGENT STARTED")

company = input("Enter company name: ")

result = news_agent(company)

print(result)