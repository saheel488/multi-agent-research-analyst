from tools.search import search_web

print("TEST FILE STARTED")

query = input("Enter your search query: ")

results = search_web(query)

for item in results:
    print(item)
    print("-" * 50)