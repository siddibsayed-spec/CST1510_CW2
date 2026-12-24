"""
session.py - Week 11: remember who is logged in.
(st.session_state survives page reruns.)
"""

import streamlit as st

# Initialise the session state with default login values
def init_session():
    """Make sure the three login values exist."""
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False
    if "username" not in st.session_state:
        st.session_state["username"] = ""
    if "role" not in st.session_state:
        st.session_state["role"] = ""

# Store the user's login status, username and role in the session state
def log_in(username, role):
    st.session_state["logged_in"] = True
    st.session_state["username"] = username
    st.session_state["role"] = role

# Reset the session values when the user logs out
def log_out():
    st.session_state["logged_in"] = False
    st.session_state["username"] = ""
    st.session_state["role"] = ""

# Protect pages from being accessed by logged-out users
def require_login():
    """Put this at the top of every page that needs a login.
    Logged out? The page stops here.
    """
    init_session()
    if not st.session_state["logged_in"]:
        st.warning("Please log in to access the Cyber Security Dashboard.")
        st.stop()

    st.sidebar.write(f"Logged in as **{st.session_state['username']}**")