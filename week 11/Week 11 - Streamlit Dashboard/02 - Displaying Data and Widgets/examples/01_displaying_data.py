"""
DISPLAYING DATA
=================
Turning a DataFrame into something someone else can actually read.
Run:  streamlit run 01_displaying_data.py
"""

import streamlit as st
import pandas as pd
st.title("Security Incident Reports")

df = pd.DataFrame({
    "name": ["Malware", "Phishing", "Failed login"],
    "open_issues": [12, 3, 0],
    "status": ["Flagged", "Flagged", "OK"],
})

# --- 1. st.dataframe - interactive, sortable, scrollable -----------

st.dataframe(df)


# --- 2. st.table - static, simpler, no sorting ---------------------

st.table(df.head(2))


# --- 3. st.metric - a big headline number, with an optional delta -----

st.metric("Flagged incidents", 2, delta=-1)


# --- 4. Status messages - colour-coded, instantly readable ---------

st.success("No security threats detected")
st.warning("Phishing incident detected")
st.error("Malware incident detected")


# --- TRY IT ------------------------------------------------------------------
# 1. Build a small DataFrame of your own and display it with st.dataframe().
# 2. Show a metric for how many rows are flagged in your DataFrame.
# 3. Use st.success/st.warning/st.error to report your flagged count,
#    choosing the right one based on whether it is 0 or more than 0.
df = pd.DataFrame({
    "incident": ["Malware", "Phishing", "Failed login"],
    "status": ["Flagged", "Flagged", "OK"]
})
st.dataframe(df)
flagged = len(df[df["status"] == "Flagged"])
st.metric("Total flagged incidents", flagged)
if flagged == 0:
    st.success("No flagged incidents")
else:
    st.warning(f"{flagged} incidents need attention")