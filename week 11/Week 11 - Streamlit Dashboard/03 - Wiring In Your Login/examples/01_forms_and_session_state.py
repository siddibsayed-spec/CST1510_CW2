"""
FORMS AND SESSION STATE
==========================
Turning Week 9's register_user/login_user into a real web form.
Run:  streamlit run 01_forms_and_session_state.py
"""

import streamlit as st 
from app_model.db import connect_database 
from app_model.schema import create_user_table 
from app_model.users import register_user, login_user
st.title("Cyber Security Login and Registration")

# --- A tiny in-memory user store, just for this example ------------------
# In your real project this is Week 10's database, not a plain dict.

conn = connect_database()
create_user_table(conn)


# --- 1. st.form() - batch inputs, nothing reruns until submit ---------
# Without a form, EVERY keystroke in a text_input reruns the whole script.
# Inside a form, nothing happens until the submit button is pressed.

with st.form("register_form"):
    new_username = st.text_input("Create a security username")
    new_password = st.text_input("Create a security password", type="password")
    submitted = st.form_submit_button("Create an account")

if submitted:
    success, message = register_user(conn, new_username, new_password)
    if success:
        st.success(message)
    else:
        st.error(message)


# --- 2. A login form, storing the result in session_state ----------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    with st.form("login_form"):
        username = st.text_input("Enter your security username")
        password = st.text_input("Enter your security password", type="password")
        login_submitted = st.form_submit_button("Access dashboard")

    if login_submitted:
        success, message = login_user(conn, username, password)
        if success:
            st.session_state.logged_in = True
            conn.close()
            st.rerun()
        else:
            st.error(message)
else:
    st.success("Welcome to the cyber security dashboard.")


# --- 3. Same idea, three fields ---------------------------------------------
# The exact login flow above gates whatever sits behind it - three domains.

if st.session_state.logged_in:
    st.write("Security incidents unlocked.")                    # AI / Data Science
    st.write("Access to incident reports granted.")                  # Cyber Security
    st.write("Network monitoring dashboard unlocked.")  # IT


# --- TRY IT ------------------------------------------------------------------
# 1. Register a user through the form, then log in as them.
# 2. Try registering the same username twice and confirm it is refused.
# 3. Explain, in one sentence, why the form's inputs do not trigger a rerun
#    on every keystroke, unlike a plain st.text_input() outside a form.
conn.close()