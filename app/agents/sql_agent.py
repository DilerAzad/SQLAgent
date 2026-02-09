import json
from openai import OpenAI
from app.tools.sql_tool import sql_tools, execute_tool
from app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)


def load_prompt():

    with open("app/prompts/sql_system_prompt.txt") as f:
        return f.read()


def run_sql_agent(user_query):

    system_prompt = load_prompt()

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_query}
        ],
        tools=sql_tools
    )

    output = response.output[0]

    # Tool call path
    if output.type == "function_call":

        tool_name = output.name
        arguments = json.loads(output.arguments)

        result = execute_tool(tool_name, arguments)

        final = client.responses.create(
            model="gpt-4.1-mini",
            input=[
                output,
                {
                    "type": "function_call_output",
                    "call_id": output.call_id,
                    "output": str(result)
                }
            ]
        )

        return final.output_text

    # Direct response path
    return response.output_text
