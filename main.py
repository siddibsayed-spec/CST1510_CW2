"""
main.py - Week 11: the home page. Register and log in here.

Run it:  streamlit run main.py
"""
# Import the required libraries and functions
import streamlit as st 
from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user
from pathlib import Path
from app_model.records import load_csv
# Configure the home page title and layout
st.set_page_config(page_title="Cyber Security Portal", layout="wide")
# Initialise the user session
init_session()
# Establish a connection to the database
conn = connect_database()
# Create the users table if it does not exist
create_user_table(conn)
# Load the repository dataset if the records table does not exist
csv_path = Path(__file__).parent / "DATA" / "raw.csv"

table_exists = conn.execute(
    "SELECT name FROM sqlite_master WHERE type='table' AND name='records'"
).fetchone()

if table_exists is None and csv_path.exists():
    load_csv(conn, csv_path)
# Display the sidebar heading and navigation instructions
st.sidebar.title("Cyber Security")
st.sidebar.caption("Repository Analysis Portal")
st.sidebar.divider()
st.sidebar.markdown("### Navigation")
st.sidebar.info("Use the menu to explore the application")
# Display the main heading and application description
st.title("Cyber Security portal")
st.markdown("##### Repository Analysis and Monitoring Platform")
st.caption("Explore repository data, analyse trends and access AI-powered insights.")
st.divider()
# Check if the user is logged in
if st.session_state["logged_in"]:
# Display a welcome message for the logged-in user
    st.success(f"You are logged in as {st.session_state['username']}.")
    st.write("Welcome to the Cyber Security Dashboard.")
    st.write("Use the menu on the left: **Data**, **Dashboard** and **Manage**.")
# Allow the user to log out of the application
    if st.button("Log out"):
# Reset the user's login session
        log_out()
# Close the database connection
        conn.close()
# Refresh the page after logging out
        st.rerun()
# Display login and registration options for logged-out users
else:
# Create three columns to centre the login and registration forms
    left, middle,right = st.columns([1,3,1])
    with middle:
# Create separate tabs for login and registration
        login_tab, register_tab = st.tabs(["Log in", "Register"])
    with login_tab:
#  Create a form to collect login details
        with st.form("login_form"):
# Allow the user to enter their username
            username = st.text_input("Enter your security username")
# Collect the password while hiding the entered characters
            password = st.text_input("Enter your security password", type="password")
# Submit the login details
            submitted = st.form_submit_button(
                "Log in", type="primary", use_container_width=True
                )
# Process the submitted login details
        if submitted:
            ok, message = login_user(conn, username, password)
# Continue if the login credentials are correct
            if ok:
# Retrieve the user's account information from the database
                user = get_user(conn, username.strip())
# Store the username and role in the user session
                log_in(user[1], user[3])
                conn.close()
# Refresh the page after a successful login
                st.rerun()
            else:
# Display an error message if login fails
                st.error(message)
# Display the registration section    
    with register_tab:
# Create a form for new users to register
        with st.form("register_form"):
# Collect the new user's registration details
            new_name = st.text_input("Choose a security username")
            new_password = st.text_input("Choose a password (8+ characters)", type="password")
            confirm = st.text_input("Confirm password", type="password")
# Submit the registration details
            registered = st.form_submit_button(
                "Create account", type="primary", use_container_width=True
                )
# Process the registration request
        if registered:
# Check whether the two passwords match
            if new_password != confirm:
                st.error("The two passwords do not match")
            else:
# Register the new user if the registration details are valid
                ok, message = register_user(conn, new_name, new_password)
# Display a success message if registration is successful
                if ok:
                    st.success(message)
                else:
# Display an error message if registration fails
                    st.error(message)
# Close the database connection
conn.close()
