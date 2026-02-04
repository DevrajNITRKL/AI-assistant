# import json
# from llm.client import call_llm

# def planner_agent(user_input: str):
#     prompt = f"""


# Schema:
# {{
#   "steps": [
#     {{ "tool": "weather", "city": "CityName" }},
#     {{ "tool": "news", "topic": "Topic" }}
#   ]
# }}

# User request:
# {user_input}
# """

#     try:
#         response = call_llm(prompt)
#         return json.loads(response)
#     except Exception:
#         return {
#             "steps": [
#                 {"tool": "weather", "city": "Delhi"},
#                 {"tool": "news", "topic": "technology"}
#             ]
#         }

import json
from llm.client import call_llm

def planner_agent(user_input: str):
    prompt = f"""

Schema:
{{
  "steps": [
    {{ "tool": "weather", "city": "CityName" }},
    {{ "tool": "news", "topic": "Topic" }}
  ]
}}

User request:
{user_input}
"""

    response = call_llm(prompt)

    try:
        plan = json.loads(response)
        return plan
    except Exception:
        # fallback ONLY if JSON breaks
        return {
            "steps": [
                {"tool": "weather", "city": "Delhi"},
                {"tool": "news", "topic": "technology"}
            ]
        }
