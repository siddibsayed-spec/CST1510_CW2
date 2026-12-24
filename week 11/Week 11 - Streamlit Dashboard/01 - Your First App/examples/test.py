"""
FORMS AND SESSION STATE
==========================
Turning Week 9's register_user/login_user into a real web form.
Run:  streamlit run 01_forms_and_session_state.py
"""

import streamlit as st 
import sys 
from pathlib import Path 

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from app_model.db import connect_database 
from app_model.schema import create_user_table 
from app_model.users import register_user, login_user
st.set_page_config(
    page_title="Cyber Security Portal",
    layout="centered",
    initial_sidebar_state="expanded"
)
st.markdown("""
<style> 

.block-container {
    max-width: 650px;
    padding-top: 3rem;
    padding-bottom: 2rem;
}
</style>
""", unsafe_allow_html=True)

st.title("Cyber Security Portal")
st.caption("secure access to your incident monitoring dashboard.")

# --- A tiny in-memory user store, just for this example ------------------
# In your real project this is Week 10's database, not a plain dict.

conn = connect_database()
create_user_table(conn)
login_tab, register_tab = st.tabs(["Log in", "Create account"])

# --- 1. st.form() - batch inputs, nothing reruns until submit ---------
# Without a form, EVERY keystroke in a text_input reruns the whole script.
# Inside a form, nothing happens until the submit button is pressed.
with register_tab:
    st.subheader("Create your account")
    st.write("Register to access the Cyber Security Portal.")
    with st.form("register_form"):
        new_username = st.text_input(
            "Username" , 
            placeholder="Create a username"
        )
        new_password = st.text_input(
            "Password", 
            type="password",
            placeholder="Create a password"
        )
        st.caption("Your password must contain  at least 8 characters.")
        submitted = st.form_submit_button(
            "Create an account",
            type="primary",
            use_container_width=True)

    if submitted:
        success, message = register_user(
            conn, new_username, new_password
        )
        if success:
            st.success(message)
        else:
            st.error(message)


# --- 2. A login form, storing the result in session_state ----------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
with login_tab:
    if not st.session_state.logged_in:
        st.subheader("Welcome back")
        st.write("Enter your credentials to continue.")
        with st.form("login_form"):
            username = st.text_input(
                "Username", 
                placeholder="Enter your username"
            )
            password = st.text_input(
                "Password", 
                type="password",
                placeholder="Enter your password"
            )
            login_submitted = st.form_submit_button(
                "Log in", 
                type="primary",
                use_container_width=True
            )

        if login_submitted:
            success, message = login_user(
                conn, username, password
            )
            if success:
                st.session_state.logged_in = True
                conn.close()
                st.switch_page("pages/1_Dashboard.py")
            else:
                st.error(message)
    else:
        conn.close()
        st.switch_page("pages/1_Dashboard.py")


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
st.divider()
st.caption("secure authentication | Cyber Security Portal")
conn.close()