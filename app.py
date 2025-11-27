import streamlit as st
from agent import agent_loop

st.title("GoodFoods Reservation Agent")

if "history" not in st.session_state:
    st.session_state.history = []

user_input = st.text_input("Ask me about reservations:")
if st.button("Send") and user_input:
    response = agent_loop(user_input, st.session_state.history)
    st.session_state.history.append(f"User: {user_input}")
    st.session_state.history.append(f"Agent: {response}")
    st.write(response)

st.subheader("Conversation History")
for msg in st.session_state.history:
    st.write(msg)