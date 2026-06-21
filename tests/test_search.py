from tools.search import search_web

print("TEST FILE STARTED")

results = search_web(
    "Latest Tesla India news"
)

for item in results:
    print(item)
    print("-" * 50)