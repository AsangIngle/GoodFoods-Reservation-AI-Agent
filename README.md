GoodFoods AI Reservation Agent 🍽️

A lightweight, tool-calling LLM agent that helps users search restaurants, get recommendations, and book reservations in real-time using Gemini 2.5 Flash, a custom tool registry, and a Streamlit UI.

Demo Video: https://drive.google.com/file/d/1-8_zyEJ7Z5qoLF0TTJxteQD3vEav0v6D/view?usp=sharing

Features

-Natural-language restaurant search
-Automated reservation handling
-Preference-based restaurant recommendations
-Tool-calling pipeline with controlled JSON responses
-Real-time UI via Streamlit
-Expandable tool registry
-Clean, modular code structure

Setup Instructions
1. Clone Repo
git clone https://github.com/AsangIngle/GoodFoods-Reservation-AI-Agent.git
cd goodfoods-agent

2. Create Virtual Environment
python3 -m venv venv
source venv/bin/activate       # macOS/Linux
venv\Scripts\activate          # Windows

3. Install Dependencies
pip install -r requirements.txt


Minimal requirements file:

streamlit
python-dotenv
google-generativeai


4. Add Your API Key
Create .env:
API_Key=YOUR_GEMINI_API_KEY

5. Generate Mock Restaurant Data (Optional)

The repo includes 100 restaurants, but you can regenerate:

python generate_data.py

6. Run the App
streamlit run app.py



Prompt Engineering Documentation

This project uses a controlled-tool-call architecture, where the model is forced to output JSON when tool usage is required.

-System Prompt Strategy
-The system prompt is deliberately strict and minimal, to avoid hallucinations.
  -The rules are explicit:
     -Only JSON when a tool is needed.
     -Identify user intent among 3 allowed intents.
     -Tools and parameters must match the registry exactly.

Why This Works

1.Reduces hallucination risk
2.Ensures predictable tool-calling
3.Keeps the LLM grounded to real data
4.Helps Streamlit handle responses consistently

Follow-up Architecture
After the tool executes:

1.The output is fed back to the LLM
2.The LLM crafts the final natural-language response

This creates a ReAct-style loop without needing LangChain.

Failure-Mode Controls

-JSON parsing method detects malformed tool calls
-If invalid JSON, fallback to conversational reply
-Tools are isolated inside tools.py to keep logic clean

Example Conversations (Different User Journeys)

1️⃣ Search Journey

User:
“Show me some Italian restaurants in Nagpur for at least 40 people.”

Model → Tool:

{"tool": "get_restaurants", "params": {"cuisine": "Italian", "location": "Nagpur", "capacity": 40}}


Tool Output → Model:
“Here are the best Italian options in Nagpur...”

2️⃣ Reservation Journey

User:
“Book Restaurant 14 for 2023-10-12 at 18:00 for 4 people.”

Model → Tool:

{"tool": "make_reservation", "params": {"restaurant_id":14,"date":"2023-10-12","time":"18:00","party_size":4}}


Tool Result:
“Reservation confirmed for Restaurant 14 on 2023-10-12 at 18:00.”

3️⃣ Recommendation Journey

User:
“I want something spicy tonight.”

Model → Tool:

{"tool": "recommend_restaurants", "params": {"preferences":"spicy"}}


Model Final:
“Based on your preference, Mexican and Indian places match...”

4️⃣ No Tool Needed

User:
“What can you help me with?”

Model Reply:
“I can help you find restaurants, recommend places, and book reservations...”

Project Architecture
/data
   restaurants.json
/tools.py
/agent.py
/app.py
/generate_data.py

tools.py

-Restaurant search logic
-Reservation validation + availability updates
-Simple recommendation engine

agent.py
-Core LLM loop
-JSON tool-call parser
-ReAct-style tool → model → final response pipeline

app.py
-Streamlit UI
-Session history
-Passes user messages into agent loop


Business Strategy Summary
Problem

Users struggle with:
-Searching restaurants across many apps
-Checking real-time availability
-Booking without manual calls

Solution
-GoodFoods Agent becomes a single conversational entry point to:
-Browse
-Compare
-Decide
-Book
all inside a chat interface.

Market Opportunity
-Restaurants increasingly want AI assistants
-GenAI bookings are becoming a competitive edge
-Local/RMFH restaurants lack automation tools

Business Model

1.B2B SaaS → Restaurants pay monthly for:
  -AI booking chatbot
  -Automated availability sync
  -User analytics
  -Upsell engine
2.Commission Per Booking (Like Zomato/OpenTable light)
3.White-label AI Assistant for restaurant websites

Why It Works
-Fast integration
-Zero infrastructure for small restaurants
-High retention because reservations = revenue
-Easy to scale with more data (menus, pricing, reviews)

