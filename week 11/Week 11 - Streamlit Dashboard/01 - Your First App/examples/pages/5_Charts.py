"""
MORE WIDGETS AND CHARTS
===========================
st.multiselect lets the user pick several options, st.number_input takes a number,
and st.line_chart draws a line. The three together make a small filter-and-chart page.
Run:  streamlit run 03_more_widgets_and_charts.py
"""

import streamlit as st
import pandas as pd

# Protect the page
from app_model.session import require_login
require_login()


df = pd.DataFrame({
    "day": pd.date_range("2026-01-01", periods=15),
    "type": ["Malware", "Phishing", "Failed login"] * 5,
    "incidents": [12, 9, 8, 15, 11, 10, 18, 14, 13,
                  20, 13, 16, 22, 17, 19],
})

st.title("Cyber Security Incident Analysis")
st.write("Analyse security incidents using interactive charts and filters.")

# Build the options from the data itself, and start with everything selected
st.divider()
st.subheader("Chart Filters")
incident_types = sorted(df["type"].unique())
chosen = st.multiselect("Incident types", incident_types, default=incident_types)
minimum = st.number_input("Minimum incidents", min_value=0, value=0, step=1)

filtered = df[df["type"].isin(chosen) & (df["incidents"] >= minimum)]
st.divider()
st.subheader("Incident Statistics")
col1, col2, col3 =st.columns(3)
col1.metric("Records shown", len(filtered))
col2.metric("Total incidents", filtered["incidents"].sum())
col3.metric("Average incidents", round(filtered["incidents"].mean(), 1) if not filtered.empty else 0)

if filtered.empty:
    st.warning("No incidents match these filters.")
else:
    st.divider()
    st.subheader("Daily Incident Trends")
    st.line_chart(filtered.set_index("day")["incidents"])
    st.divider()
    st.subheader("Incident Records")
    display_df = filtered.copy()
    display_df["day"] = display_df["day"].dt.strftime("%Y-%m-%d")
    st.dataframe(display_df, hide_index=True)
    st.divider()
    st.subheader("Total Incidents by type")
    # calculate and display the total incidents per incident type 
    total_incidents = filtered.groupby("type")["incidents"].sum()
    st.bar_chart(total_incidents)


# --- TRY IT ------------------------------------------------------------------
# 1. Add a st.bar_chart of the total sales per city (use groupby).
# 2. Choose no cities at all and check that the warning appears.

# Navigation buttons
st.divider ()
if st.button("Back", key="charts_back"):
    st.switch_page("pages/4_Filtering.py")

if st.button("Next", key="charts_next"):
    st.switch_page("pages/6_Layout.py")

# Logout button
if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.switch_page("test.py")