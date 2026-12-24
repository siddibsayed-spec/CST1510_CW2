"""
WIDGETS AND THE RERUN MODEL
==============================
The single most important idea in Streamlit: every interaction reruns your
WHOLE script, top to bottom.
Run:  streamlit run 02_widgets_and_reruns.py
"""

import streamlit as st
from app_model.session import require_login
require_login()
st.title("Security Monitoring Controls")
st.write("Monitor security incidents and manage security alerts.")
st.divider()
st.subheader("Monitoring Settings")
# --- 1. Widgets return their current value ---------------------------

name = st.text_input("Security analyst name")
st.write("Security analyst:", name)
count = st.slider("Risk threshold", 0, 100, 50)
choice = st.selectbox("Incident type", ["Malware", "Phishing", "Failed login"])

st.write(f"Selected incident: {choice}")
st.write(f" Risk threshold is {count}")


# --- 2. Moving a widget reruns the ENTIRE script from the top -----------
# Not just this line - every line above, again, from st.title() down.
# This keeps the mental model simple: no callbacks, no event handlers.

if st.button("Run simulated security scan"):
    st.success(f"Simulated scan completed for {choice}.")


# --- 3. The catch: ordinary variables reset on every rerun -----------
st.divider()
st.subheader("Security Alert Management")
if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Report security alert"):
    st.session_state.count += 1

st.metric("Total reported alerts:", st.session_state.count)

# Without session_state, "Total clicks" would go back to 0 every single
# rerun - a plain variable does not survive the script running again.


# --- TRY IT ------------------------------------------------------------------
# 1. Add a checkbox and print whether it is checked.
# 2. Add your own st.session_state counter that decreases instead of increases.
# 3. Explain, in one sentence, why a plain Python variable cannot be used to
#    count clicks across reruns, but st.session_state can.
Checked = st.checkbox("show flagged incidents")
st.write("Checked:",Checked )
if Checked:
    st.warning("2 flagged incidents require investigation.")
if "remaining" not in st.session_state:
    st.session_state.remaining = 2
if st.button("Resolve security alert"):
    if st.session_state.remaining > 0:
        st.session_state.remaining -= 1
    else:
        st.info("No remaining alerts to resolve.")
st.metric("Remaining unresolved alerts", st.session_state.remaining)
st.divider()
col1, col2, = st.columns(2)
if col1.button("Back", key="widgets_back"):
    st.switch_page("pages/1_Dashboard.py")
if col2.button("Next", key="widgets_next"):
    st.switch_page("pages/3_Data.py")

if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.switch_page("test.py")