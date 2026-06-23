from graph.workflow import workflow

print("LANGGRAPH STARTED")

query = input(
    "Enter company/topic: "
)

result = workflow.invoke(
    {
        "query": query
    }
)

print(
    result["final_report"]
)