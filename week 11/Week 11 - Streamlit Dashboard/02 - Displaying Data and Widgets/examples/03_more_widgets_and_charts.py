"""
MORE WIDGETS AND CHARTS
===========================
st.multiselect lets the user pick several options, st.number_input takes a number,
and st.line_chart draws a line. The three together make a small filter-and-chart page.
Run:  streamlit run 03_more_widgets_and_charts.py
"""

import pandas as pd
import streamlit as st

df = pd.DataFrame({
    "day": pd.date_range("2026-01-01", periods=10),
    "type": ["Malware", "Phishing"] * 5,
    "incidents": [12, 9, 15, 11, 18, 14, 20, 13, 22, 17],
})

st.title("Cyber Security Incident Analysis")
st.write("Analyse security incidents using interactive charts and filters.")

# Build the options from the data itself, and start with everything selected
incident_types = sorted(df["type"].unique())
chosen = st.multiselect("Incident types", incident_types, default=incident_types)
minimum = st.number_input("Minimum incidents", min_value=0, value=0, step=1)

filtered = df[df["type"].isin(chosen) & (df["incidents"] >= minimum)]
st.metric("Records shown", len(filtered))

if filtered.empty:
    st.warning("No incidents match these filters.")
else:
    st.line_chart(filtered.set_index("day")["incidents"])
    st.dataframe(filtered, hide_index=True)
    # calculate and display the total incidents per incident type 
    total_incidents = filtered.groupby("type")["incidents"].sum()
    st.bar_chart(total_incidents)


# --- TRY IT ------------------------------------------------------------------
# 1. Add a st.bar_chart of the total sales per city (use groupby).
# 2. Choose no cities at all and check that the warning appears.

