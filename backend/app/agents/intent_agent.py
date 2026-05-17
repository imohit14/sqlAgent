import json
from langchain_core.prompts import PromptTemplate
from app.config import get_llm

def run_intent_agent(state):
    llm = get_llm()

    prompt = PromptTemplate.from_template("""
    Extract structured intent from user query.

    Query:
    {query}

    Return JSON with:
    metric, filters, group_by, time_range
    """)

    chain = prompt | llm

    response = chain.invoke({"query": state["user_query"]})

    try:
        intent = json.loads(response.content)
    except:
        intent = {"raw": response.content}

    return {**state, "intent": intent}