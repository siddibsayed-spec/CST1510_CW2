"""
PROTECTING A PAGE
====================
Everything below the login gate is invisible until session_state says
otherwise - the same idea a real multi-page app uses on every page.
Run:  streamlit run 02_protecting_a_page.py
"""

import streamlit as st

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


def require_login():
    """Stop the rest of the page from running unless logged in."""
    if not st.session_state.logged_in:
        st.warning("Please log in to access the security dashboard.")
        st.stop()     # <- everything after this line never runs


# --- 2. The gate - nothing past this point renders for a logged-out user ---

require_login()
if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()

st.title("Protected Cyber Security  Dashboard")
st.write("You now have access to security incident records.")


# --- 3. In a real multi-page app, every page file starts with this same
# check - each page is its own script, so each one needs its own gate.
# Streamlit's own newer st.login()/st.user (OIDC-based) can do this for you
# against a real identity provider - worth knowing exists, even though this
# module builds the check by hand to actually understand it.


# --- TRY IT ------------------------------------------------------------------
# 1. Run this, click "Log in (demo)", and confirm the dashboard appears.
# 2. Click "Log out (demo)" and confirm st.stop() hides it again.
# 3. Explain, in one sentence, what st.stop() actually does to the rest of
#    the script.
