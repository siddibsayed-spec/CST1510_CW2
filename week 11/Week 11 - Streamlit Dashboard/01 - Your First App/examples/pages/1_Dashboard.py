"""
YOUR FIRST APP
================
Not a script you run with `python` - a page you run with `streamlit run`.
Run:  streamlit run 01_your_first_app.py
"""
import streamlit as st
import pandas as pd

# Protect the dashboard from unauthorised users
from app_model.session import require_login
require_login()

# --- 1. st.title, st.header, st.write - the basics ------------------

st.title("Cyber Security Dashboard")
st.header("Welcome to the Cyber Security Dashboard.")
st.write("View and analyse security incident records.")


# --- 2. Markdown works too ------------------------------------------

st.markdown("**security overview:** Review flagged incidents and potential threats.")


# --- 3. st.write is the swiss-army display tool ----------------------
# It handles text, numbers, dicts, lists - almost anything - without you
# needing to pick a specific function.
st.subheader("Security Incident Summary")
col1, col2, col3 = st.columns(3)
col1.metric("Total incidents", 5)
col2.metric("Flagged incidents", 2)
col3.metric("Not flagged", 3)

st.write("Incident types: Malware, Phishing and Failed login")


# --- 4. Every st.something() call draws one element, top to bottom -------
# Your script runs like a normal Python file, start to finish - each line
# that calls streamlit adds one more thing to the page, in order.

st.write("Review recorded network activity.")
st.write("Identify incidents that require investigation.")


# --- 5. Same idea, three fields ---------------------------------------------
# Same st.write() page, three audiences who never need to run any Python.

st.write("Analyse security incident patterns.")  # AI / Data Science
st.write("Identify potential security threats.")       # Cyber Security
st.write("Review network incident records.")             # IT


st.title("Security Incident Report.")
df = pd.DataFrame({
    "Status" : ["Flagged", "Not flagged"],
    "Incidents": [2,3]
})
st.bar_chart(df, x="Status", y="Incidents")
st.write("Flagged incidents require further investigation.")
st.write("Use the next page to explore security controls.")

if st.button("Next", key="dashboard_next"):
    st.switch_page("pages/2_Widgets.py")

if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.switch_page("test.py")
