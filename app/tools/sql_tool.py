from app.services.db_service import run_sql_query
from app.utils.query_validator import validate_query


sql_tools = [
    {
        "type": "function",
        "name": "run_sql_query",
        "description": "Execute SQL query on sales database",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "SQL query"
                }
            },
            "required": ["query"]
        }
    }
]


def execute_tool(tool_name, arguments):

    if tool_name != "run_sql_query":
        return "Unknown tool"

    query = arguments["query"]

    if not validate_query(query):
        return "Query blocked for safety."

    return run_sql_query(query)
