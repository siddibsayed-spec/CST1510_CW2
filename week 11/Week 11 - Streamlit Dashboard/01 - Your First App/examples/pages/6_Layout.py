"""
LAYOUT AND CACHING
=====================
Organising a page that has more than one thing on it, and not re-fetching
slow data on every single rerun.
Run:  streamlit run 01_layout_and_caching.py
"""

import streamlit as st
import pandas as pd
import time

# --- 0. Page config - the very first Streamlit command, always -----------

st.set_page_config(page_title="Cyber security dashboard")

from app_model.session import require_login
require_login()
st.title("Cyber Security Incident Overview")
st.write("Monitor and analyse security incidents by region, category and risk level.")
st.divider()
incidents = pd.DataFrame({
    "incident_id" : range(1, 10),
    "region" : ["UAE", "UAE", "UAE",
                "SA", "SA", "SA",
                "UK", "UK", "UK"],
    "type": ["Malware", "Phishing", "Failed login"] * 3,
    "severity" : ["high", "low", "high",
                  "high", "low", "low",
                  "low", "high", "low"]
})
incidents["flagged"] = incidents["severity"] == "high"
# --- 1. Columns - side by side, not stacked -----------------------




# --- 2. Sidebar - great for filters, keeps the main page clean ---------

st.sidebar.title("Security filters")
region = st.sidebar.selectbox(
    "Region",["All"] + sorted(incidents["region"].unique())
)

category = st.sidebar.selectbox(
    "Incident category",
    ["All"] + sorted(incidents["type"].unique())
)
filtered_incidents = incidents.copy()
if region != "All":
    filtered_incidents = filtered_incidents[
        filtered_incidents["region"] == region
    ]
if category != "All":
    filtered_incidents = filtered_incidents[
        filtered_incidents["type"] == category
    ]
st.subheader("Incident Statistics")
left, right = st.columns(2)
left.metric("Total incidents", len(filtered_incidents))
right.metric("Flagged incidents", int(filtered_incidents["flagged"].sum()))
# --- 3. Tabs - grouping related views without a second page --------

tab1, tab2 = st.tabs(["Incident Overview", "Incident Details"])
tab1.write("Summary of security incidents.")
tab2.write("Detailed information about security incidents.")


# --- 4. Expander - hides detail until someone actually wants it ---------

with st.expander("Security information"):
    st.write("Additional information about security incidents.")


# --- 4b. A quick chart, straight from a DataFrame ---------------------
# No separate plotting library needed for something this simple.
st.divider()
st.subheader("Incidents by Category")
chart_data = filtered_incidents.groupby("type").size()
st.bar_chart(chart_data)


# --- 4c. Two widgets that look identical need a key -----------------------
# Streamlit tracks a widget by its type, label and position. Two identical
# st.button("Click me") calls crash with StreamlitDuplicateElementId - a
# unique key= (or a different label) tells them apart.
st.divider()
st.subheader("Incident Records")
if st.button("View all incidents", key="click_left"):
    st.dataframe( filtered_incidents, hide_index=True)

if st.button("View flagged incidents ", key="click_right"):
    st.dataframe(
        filtered_incidents[filtered_incidents["flagged"]],
    hide_index=True
    )


# --- 5. @st.cache_data - slow work runs ONCE, then reuses the result -----
# Every rerun would otherwise repeat this "slow" load - cache makes it fast
# after the first run. The cache clears automatically if the input changes.

@st.cache_data
def slow_load(data):
    time.sleep(1)     # pretend this is a real, slow operation
    return data

df = slow_load(filtered_incidents)  
with st.expander("View cached incident records"):  # slow the first time this specific n is used, instant after
    st.dataframe(df, hide_index=True)


# --- 6. Same idea, three fields ---------------------------------------------
# Sidebar filters, columns and cache already ran above - three domains reusing them.

st.divider()
st.subheader("Security Risk Analysis")                # AI / Data Science
tab_overview, tab_by_group = st.tabs([" Security Overview", "Incident groups"])
tab_overview.write("Summary of Cyber Security.")

sev_tab_high, sev_tab_low = st.tabs(["High risk", "Low risk"])           # Cyber Security
sev_tab_high.write(" Security incidents requiring immediate attention.")
sev_tab_low.write("Security incidents with low risk")

@st.cache_data
def refresh_feed():
    return pd.DataFrame({"ip": ["10.0.0.5", "10.0.0.6"], 
                         "severity": ["high", "low"]})

feed = refresh_feed()
sev_tab_high.dataframe(
    filtered_incidents[filtered_incidents["severity"] == "high"],
    hide_index=True
)
sev_tab_low.dataframe(
    filtered_incidents[filtered_incidents["severity"] == "low"],
    hide_index=True
)
st.divider()
st.subheader("Incident Breakdown")
env_col1, env_col2 , env_col3 = st.columns(3)                                                # IT
env_col1.metric("Malware incidents",
                len(filtered_incidents[filtered_incidents["type"] == "Malware"]))
env_col2.metric("Phishing incidents",
                len(filtered_incidents[filtered_incidents["type"] == "Phishing"]))
env_col3.metric("Failed login incidents",
                len(filtered_incidents[filtered_incidents["type"] == "Failed login"]))



# --- TRY IT ------------------------------------------------------------------
# 1. Put two st.metric() calls side by side using st.columns(2).
# 2. Add a second cached function and confirm it is only slow on its first
#    call, not every rerun.
# 3. Explain, in one sentence, what happens to the cache if slow_load(5) is
#    called again with a different number, like slow_load(10).
# 4. Delete the key= from one of the two "Click me" buttons and run this
#    file again - read the error Streamlit shows on the page, then put it
#    back.
col1, col2 = st.columns(2)
col1.metric("High risk incidents",
            len(filtered_incidents[filtered_incidents["severity"] == "high"]))
col2.metric("Low risk incidents",
            len(filtered_incidents[filtered_incidents["severity"]== "low"]))
@st.cache_data
def load_incidents():
    time.sleep(2)
    return pd.DataFrame({"type": ["Malware", "Phishing", "Failed login"]})
st.divider()
st.subheader("Available Incident Categories")
st.dataframe(load_incidents(), hide_index=True)
st.divider()
if st.button("Back", key="layout_back"):
    st.switch_page("pages/5_Charts.py")
if st.button("Return to Dashboard", key="layout_home"):
    st.switch_page("pages/1_Dashboard.py")

if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.switch_page("test.py")