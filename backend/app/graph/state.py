from typing import TypedDict, Any

class AgentState(TypedDict):
    user_query: str
    intent: dict
    sql_query: str
    validated: bool
    result: Any
    error: str