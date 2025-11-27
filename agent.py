import os
import json
import google.generativeai as genai
from dotenv import load_dotenv
from tools import tools

load_dotenv()
genai.configure(api_key=os.getenv("API_Key"))
model = genai.GenerativeModel("models/gemini-2.5-flash")

SYSTEM_PROMPT = """
You are a helpful reservation agent for GoodFoods. Determine user intent from their message.
Intents: search restaurants, make reservation, get recommendations.
If you need to call a tool, respond ONLY with JSON: {"tool": "tool_name", "params": {...}}.
Otherwise, respond conversationally.
Tools: get_restaurants (params: cuisine, location, capacity), make_reservation (params: restaurant_id, date, time, party_size), recommend_restaurants (params: preferences).
"""

def call_llm(messages):
    response = model.generate_content(messages)
    return response.text.strip()

def parse_tool_call(response):
    try:
        data = json.loads(response)
        if "tool" in data and "params" in data:
            return data["tool"], data["params"]
    except:
        return None, None

def agent_loop(user_input, history):
    messages = [SYSTEM_PROMPT] + history + [f"User: {user_input}"]
    llm_response = call_llm(messages)
    
    tool, params = parse_tool_call(llm_response)
    if tool and tool in tools:
        result = tools[tool](**params)
        # Feed result back to LLM for final response
        follow_up = call_llm(messages + [f"Tool result: {result}"])
        return follow_up
    else:
        return llm_response