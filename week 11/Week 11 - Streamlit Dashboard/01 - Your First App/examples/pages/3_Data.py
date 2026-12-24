"""
DISPLAYING DATA
=================
Turning a DataFrame into something someone else can actually read.
Run:  streamlit run 01_displaying_data.py
"""

import streamlit as st
import pandas as pd

# Protect the page
from app_model.session import require_login
require_login()


st.title("Security Incident Reports.")
st.write("Review security incident records and identify potential threats")
st.divider()

df = pd.DataFrame({
    "name": ["Malware", "Phishing", "Failed login"],
    "open_issues": [12, 3, 0],
    "status": ["Flagged", "Flagged", "OK"],
})

# --- 1. st.dataframe - interactive, sortable, scrollable -----------
st.subheader("Security Incident Records")
st.dataframe(df, hide_index=True)


# --- 2. st.table - static, simpler, no sorting ---------------------
st.subheader("Priority Incidents")
st.table(df.head(2))


# --- 3. st.metric - a big headline number, with an optional delta -----
st.divider()
st.subheader("Incident Statistics")
col1, col2, col3 = st.columns(3)

col1.metric("Incident types", len(df))
col2.metric("Flagged types", len(df[df["status"] == "Flagged"]))
col3.metric("Open issues", df["open_issues"].sum())


# --- 4. Status messages - colour-coded, instantly readable ---------
st.subheader("Security Status")
st.success("No open failed login issues")
st.warning("Phishing incident detected")
st.error("Malware incident detected")


# --- TRY IT ------------------------------------------------------------------
# 1. Build a small DataFrame of your own and display it with st.dataframe().
# 2. Show a metric for how many rows are flagged in your DataFrame.
# 3. Use st.success/st.warning/st.error to report your flagged count,
#    choosing the right one based on whether it is 0 or more than 0.
st.divider()
st.subheader("Incident Status Summary")
df = pd.DataFrame({
    "incident": ["Malware", "Phishing", "Failed login"],
    "status": ["Flagged", "Flagged", "OK"]
})
st.dataframe(df, hide_index=True)
flagged = len(df[df["status"] == "Flagged"])
st.metric("Total flagged incidents", flagged)
if flagged == 0:
    st.success("No flagged incidents")
else:
    st.warning(f"{flagged} incidents need attention")

# Navigation buttons
if st.button("Back", key="data_back"):
    st.switch_page("pages/2_Widgets.py")

if st.button("Next", key="data_next"):
    st.switch_page("pages/4_Filtering.py")

# Logout button
if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.switch_page("test.py")