# import json
# from langchain_core.prompts import PromptTemplate
# from app.config import get_llm

# def run_validator(state):
#     sql = state["sql_query"]

#     # Rule-based safety
#     forbidden = ["drop", "delete", "update", "insert", "alter"]
#     if any(word in sql.lower() for word in forbidden):
#         return {**state, "validated": False, "error": "Unsafe SQL"}

#     llm = get_llm()

#     prompt = PromptTemplate.from_template("""
#     Validate SQL:

#     {sql}

#     Return JSON:
#     {{ "valid": true/false, "error": "..." }}
#     """)

#     chain = prompt | llm

#     response = chain.invoke({"sql": sql})

#     try:
#         result = json.loads(response.content)
#     except:
#         result = {"valid": False, "error": "Parsing failed"}

#     return {
#         **state,
#         "validated": result["valid"],
#         "error": result["error"]
#     }


def run_validator(state):
    sql = state.get("sql_query", "").lower()

    forbidden = ["drop", "delete", "update", "insert", "alter"]

    if any(word in sql for word in forbidden):
        return {
            **state,
            "validated": False,
            "error": "Unsafe SQL detected"
        }

    return {
        **state,
        "validated": True,
        "error": ""
    }