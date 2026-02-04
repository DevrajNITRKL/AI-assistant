def verifier_agent(results):
    if not results:
        return {"error": "No results found"}

    return {
        "status": "success",
        "data": results
    }
