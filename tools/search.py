from ddgs import DDGS

def search_web(query: str):

    with DDGS() as ddgs:

        results = list(
            ddgs.text(
                query,
                max_results=5
            )
        )

    print(f"Found {len(results)} results")

    return results