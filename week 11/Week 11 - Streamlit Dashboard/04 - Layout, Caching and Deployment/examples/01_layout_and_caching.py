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


# --- 1. Columns - side by side, not stacked -----------------------

left, right = st.columns(2)
left.metric("Total incidents", 5)
right.metric("Flagged incidents", 2)


# --- 2. Sidebar - great for filters, keeps the main page clean ---------

st.sidebar.title("Security filters")
region = st.sidebar.selectbox("Region", ["UAE", "SA", "UK"])


# --- 3. Tabs - grouping related views without a second page --------

tab1, tab2 = st.tabs(["Incident Overview", "Incident Details"])
tab1.write("Summary of security incidents.")
tab2.write("Detailed information about security incidents.")


# --- 4. Expander - hides detail until someone actually wants it ---------

with st.expander("Security information"):
    st.write("Additional information about security incidents.")


# --- 4b. A quick chart, straight from a DataFrame ---------------------
# No separate plotting library needed for something this simple.

chart_data = pd.DataFrame({"incidents": [4, 1, 9]}, index=["Malware", "Phishing", "Failed login"])
st.bar_chart(chart_data)


# --- 4c. Two widgets that look identical need a key -----------------------
# Streamlit tracks a widget by its type, label and position. Two identical
# st.button("Click me") calls crash with StreamlitDuplicateElementId - a
# unique key= (or a different label) tells them apart.

st.button("View incident", key="click_left")
st.button("View incident", key="click_right")


# --- 5. @st.cache_data - slow work runs ONCE, then reuses the result -----
# Every rerun would otherwise repeat this "slow" load - cache makes it fast
# after the first run. The cache clears automatically if the input changes.

@st.cache_data
def slow_load(n):
    time.sleep(1)     # pretend this is a real, slow operation
    return pd.DataFrame({"incident id": range(1,n + 1)})

df = slow_load(5)     # slow the first time this specific n is used, instant after
st.dataframe(df)


# --- 6. Same idea, three fields ---------------------------------------------
# Sidebar filters, columns and cache already ran above - three domains reusing them.

st.sidebar.selectbox("Incident category", ["Malware", "Phishing", "Failed login"])                     # AI / Data Science
tab_overview, tab_by_group = st.tabs([" Security Overview", "Incident groups"])
tab_overview.write("Summary of Cyber Security.")

sev_tab_high, sev_tab_low = st.tabs(["High risk", "Low risk"])           # Cyber Security
sev_tab_high.write(" Security Incidents requiring immidiate attention.")

@st.cache_data
def refresh_feed():
    return pd.DataFrame({"ip": ["10.0.0.5"], "severity": ["high"]})

st.dataframe(refresh_feed())

env_col1, env_col2 = st.columns(2)                                                # IT
env_col1.metric("Malware incidents", 4)
env_col2.metric("Phishing incidents", 1)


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
col1.metric("High risk incidents", 2)
col2.metric("Low risk incidents", 3)
@st.cache_data
def load_incidents():
    time.sleep(2)
    return pd.DataFrame({"type": ["Malware", "Phishing", "Failed login"]})
st.dataframe(load_incidents())