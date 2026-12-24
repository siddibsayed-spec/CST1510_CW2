"""
pages/3_Manage.py - Week 11: add, edit and delete rows.
"""
# Import the required libraries and functions
import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import add_record, delete_record, get_all_records, get_columns, update_record
from app_model.session import require_login
# Configure the management page title and layout
st.set_page_config(page_title="Manage Cyber Security Data", layout="wide")
# Prevent unauthorised access to the management page
require_login()
# Display the sidebar heading
st.sidebar.title("Cyber Security")
st.sidebar.caption("Repository Analysis Portal")
st.sidebar.divider()
# Display the management page heading and description
st.title("Repository Management")
st.markdown("##### Cyber Security Record Management")
st.caption("Add, update and delete GitHub repository records.")
st.divider()
# Establish a connection to the database
conn = connect_database()
# Retrieve all repository records from the database
df = get_all_records(conn)
# Display a message if the database is empty
if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    conn.close()
    st.stop()
# Retrieve the column names from the database
columns = get_columns(conn)
# Identify which columns contain numerical values
is_number = {c: pd.api.types.is_numeric_dtype(df[c]) for c in columns}
# Create separate tabs for adding, editing and deleting records
add_tab, edit_tab, delete_tab = st.tabs(["Add Record", "Edit Record", "Delete Record"])
# Allow users to add new repository records
with add_tab:
    with st.form("add_form"):
# Create an empty dictionary to store user inputs
        values = {}
# Create an input field for each column
        for column in columns:
# Display a numerical input for number columns
            if is_number[column]:
                values[column] = st.number_input(column, min_value=0, value=0, step=1)
            else:
                values[column] = st.text_input(column)
# Submit the new repository record
        if st.form_submit_button("Add Record", type="primary", use_container_width=True):
            try:
# Add the new record to the database
                add_record(conn, values)
                st.success("Row added.")
# Display an error message if the input is invalid
            except ValueError as error:
                st.error(str(error))
# Allow users to update existing repository records
with edit_tab:
# Allow users to enter the ID of the record they want to edit
    row_id = st.number_input("row_id (shown on the Data page)", min_value=1, step=1, key="edit_id")
# Allow users to select the column they want to update
    column = st.selectbox("Column to change", columns, key="edit_col")
    if is_number[column]:
        new_value = st.number_input("New value", min_value=0, value=0, step=1, key="edit_number")
    else:
        new_value = st.text_input("New value", key="edit_text")
    if st.button("Save changes", type="primary", use_container_width=True):
        try:
            if update_record(conn, int(row_id), column, new_value):
                st.success("Updated.")
            else:
                st.error("No row has that id.")
        except ValueError as error:
            st.error(str(error))

# Allow users to delete repository records
with delete_tab:
# Allow users to enter the ID of the record they want to delete
    delete_id = st.number_input("row_id of the row to delete", min_value=1, step=1, key="delete_id")
# Request confirmation before permanently deleting a record
    sure = st.checkbox("I confirm that i want to permanently delete this record.")
# Enable the delete button only after confirmation
    if st.button("Delete Record", disabled=not sure, use_container_width=True):
# Delete the selected record and display the result
        if delete_record(conn, int(delete_id)):
            st.success("Deleted.")
        else:
            st.error("No row has that id.")
# Close the database connection
conn.close()