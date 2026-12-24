"""
pages/4_Ask_AI.py - Week 12: chat with an AI about your data.
"""
# Import the required libraries and functions
import os

import streamlit as st

from app_model.ai import AI_PROVIDER, ask_ai
from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login
# Configure the AI assistant page title and layout
st.set_page_config(page_title="Cyber Security AI Assistant", layout="wide")
# Only allow logged-in users to access the AI assistant
require_login()
# Display the sidebar heading
st.sidebar.title("Cyber Security")
st.sidebar.caption("Repository Analysis Portal")
st.sidebar.divider()

# Define a function to retrieve the API key
def find_api_key():
    """Look in an environment variable first, then in .streamlit/secrets.toml."""
# Check if the API key is stored in an environment variable
    key = os.environ.get("AI_API_KEY")
# Return the API key if it exists
    if key:
        return key
# Check Streamlit secrets for the API key
    try:
        return st.secrets["AI_API_KEY"]
    except Exception:          # no secrets file, or no such key
        return None

# Display the AI assistant heading and description
st.title("Cyber Security AI Assistant")
st.markdown("##### Intelligent Repository Analysis")
st.write("Ask questions and gain insights about GitHub repository data.")
# Display the AI service provider
st.caption(f"Provider: {AI_PROVIDER}")
st.divider()
# Retrieve the API key using the function
api_key = find_api_key()
# Display instructions if the API key is missing
if not api_key:
    st.info(
        "This page needs an API key.\n\n"
        "1. Get a free key at console.groq.com (or use an OpenAI key).\n"
        "2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.\n"
        "3. Paste your key in it, then restart the app."
    )
    st.stop()
# Establish a connection to the database
conn = connect_database()
# Retrieve repository records for AI analysis
df = get_all_records(conn)
# Close the database connection
conn.close()
# Display a message if the database is empty
if df.empty:
    st.info("The database is empty. Run `python load_data.py` first.")
    st.stop()
# Initialise the chat history if it does not exist
if "chat" not in st.session_state:
# Create an empty list to store chat messages
    st.session_state["chat"] = []
# Display suggested questions when the chat is empty
if not st.session_state["chat"]:
    st.subheader("How can I assist you?")
    st.write("Explore your repository data using the AI assistant.")

    st.markdown("""
    **Suggested questions:**
    - How many repositories are in the dataset?
    - What programming languages are included?
    - What information does the dataset contain?
    """)
# Display previous messages from the chat history
for message in st.session_state["chat"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])
# Allow users to enter questions about the repository data
question = st.chat_input("Ask a question about the GitHub repository data")
# Process the question entered by the user
if question:
    with st.chat_message("user"):
        st.write(question)
# Display a loading message while the AI generates a response
    with st.spinner("Thinking..."):
# Send the question, repository data and chat history to the AI function
        answer = ask_ai(question, df, api_key, st.session_state["chat"])
# Display the AI-generated response
    with st.chat_message("assistant"):
        st.write(answer)
# Save the user's question and AI response in the chat history
    st.session_state["chat"] += [
        {"role": "user", "content": question},
        {"role": "assistant", "content": answer},
    ]
# Allow users to clear their chat history
if st.session_state["chat"] and st.button("Clear chat"):
# Remove all previous chat messages
    st.session_state["chat"] = []
# Refresh the page after clearing the chat
    st.rerun()