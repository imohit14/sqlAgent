from langchain_core.prompts import ChatPromptTemplate
from app.config import get_llm
from app.tools.schema_loader import get_schema


def run_sql_generator(state):
    llm = get_llm()

    prompt = ChatPromptTemplate.from_messages([
    ("system", """
    You are an expert SQL generator.

    IMPORTANT RULES:
    - If query involves time → ALWAYS aggregate (month/year)
    - Use DATE_TRUNC('month', column)
    - Avoid raw timestamps
    - Always ORDER BY date

    """),
    ("human", """
    Schema:
    {schema}

    User Query:
    {query}

    Generate ONLY SQL query.
    """)
])

    chain = prompt | llm

    response = chain.invoke({
        "schema": get_schema(),
        "query": state["user_query"]
    })

    sql_query = response.content.strip()

    # Clean markdown
    if "```" in sql_query:
        sql_query = sql_query.split("```")[1].replace("sql", "").strip()

    return {
        **state,
        "sql_query": sql_query
    }