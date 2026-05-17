from fastapi import APIRouter
from pydantic import BaseModel
from app.graph.graph_builder import build_graph

router = APIRouter()
graph = build_graph()

class QueryRequest(BaseModel):
    query: str

@router.post("/query")
def run_query(request: QueryRequest):
    state = {
        "user_query": request.query,
        "intent": {},
        "sql_query": "",
        "validated": False,
        "result": None,
        "error": ""
    }

    result = graph.invoke(state)

    return result