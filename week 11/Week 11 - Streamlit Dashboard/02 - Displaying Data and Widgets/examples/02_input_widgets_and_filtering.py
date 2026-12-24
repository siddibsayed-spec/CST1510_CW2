"""
INPUT WIDGETS, FILTERING A DATAFRAME LIVE
=============================================
Using a widget's return value to filter what is shown - the core pattern
behind almost every dashboard.
Run:  streamlit run 02_input_widgets_and_filtering.py
"""

import streamlit as st
import pandas as pd 
st.title("Security Incident Filtering")
st.write("Search and filter security incidents by type, severity and risk score.")

df = pd.DataFrame({
    "name": ["Incident-1", "Incident-2", "Incident-3", "Incident-4"],
    "type": ["Malware", "Phishing", "Failed login", "Malware"],
    "risk_score": [85, 60, 20, 95],
})

# --- 1. A selectbox built from the data itself, not hard-coded ---------

options = ["all"] + sorted(df["type"].unique())
chosen_type = st.selectbox("Incident type", options)


# --- 2. Filter the DataFrame using the widget's return value ------------

if chosen_type != "all":
    filtered = df[df["type"] == chosen_type]
else:
    filtered = df

st.dataframe(filtered)
st.metric("Showing incidents", len(filtered))


# --- 3. A slider filtering a numeric column -----------------------------

threshold = st.slider("Minimum risk score", 0, 100, 0)
above_threshold = df[df["risk_score"] >= threshold]
st.write(f"{len(above_threshold)} incident(s) with {threshold}+ risk score")


# --- 4. A checkbox toggling what's shown --------------------------------

show_only_flagged = st.checkbox("Show only high risk incidents")
if show_only_flagged:
    st.dataframe(df[df["risk_score"] >= 80])
else:
    st.dataframe(df)


# --- 5. Same idea, three fields ---------------------------------------------
# The type selectbox above already IS the IT version. Two more domains.

risk_df = pd.DataFrame({"category": ["Malware", "Phishing", "Malware"], "score": [85, 60, 95]})
chosen_category = st.selectbox("Category", ["all"] + sorted(risk_df["category"].unique()))
category_filtered = risk_df if chosen_category == "all" else risk_df[risk_df["category"] == chosen_category]
st.metric("Average risk score", category_filtered["score"].mean())              # AI / Data Science

incidents_df = pd.DataFrame({"name": ["Incident-1", "Incident-2", "Incident-3"],"severity" : ["high","medium", "low"]})
chosen_severity = st.selectbox("Severity", ["all"] + sorted(incidents_df["severity"].unique()))
severity_filtered = incidents_df if chosen_severity == "all" else incidents_df[incidents_df["severity"] == chosen_severity]
st.dataframe(severity_filtered)                                             # Cyber Security


# --- TRY IT ------------------------------------------------------------------
# 1. Add a text_input that filters df by name (partial match, case-insensitive).
# 2. Combine the type selectbox and the issues slider into one filter.
# 3. Explain, in one sentence, why the selectbox's options come from
#    df["type"].unique() rather than being typed out by hand.
search = st.text_input("Search incident name")
st.dataframe(df[df["name"].str.contains(search, case=False, regex=False)])
combined = filtered[filtered["risk_score"] >= threshold]
st.dataframe(combined)
# it gets the incident types from DataFrame without repeating them or typing them manually 