from app.tools.db_tool import execute_query

def run_formatter(state):
    if not state["validated"]:
        return {**state, "result": None}

    result = execute_query(state["sql_query"])

    if isinstance(result, dict) and "error" in result:
        return {
            **state,
            "validated": False,
            "error": result["error"],
            "result": None
        }

    return {**state, "result": result}