"""
pages/1_Data.py - Week 11: look at the data, search it and sort it.
"""
# Import the libraries and functions needed for the data page
import streamlit as st

from app_model.db import connect_database
from app_model.records import count_records, get_all_records, get_columns, search_records
from app_model.session import require_login
# Configure the page title and layout
st.set_page_config(page_title="Cyber Security Data", layout="wide")
# Prevent users from accessing the page without logging in
require_login()
# Display the sidebar heading
st.sidebar.title("Cyber Security")
st.sidebar.caption("Repository Analysis Portal")
st.sidebar.divider()
# Display the main heading and page description
st.title("Repository Data Explorer")
st.markdown("##### Cyber Security Data Management")
st.caption("Explore, search, filter and analyse GitHub repository records.")
st.divider()
# Connect to the SQLite database
conn = connect_database()
# Retrieve repository records and handle missing data tables
try:
    df = get_all_records(conn)
except Exception:    # the records table does not exist yet
    st.info("The database has no data yet. Run `python load_data.py` in the terminal first.")
    conn.close()
    st.stop()

# search
st.subheader("Search and Filter")
st.caption("Use the options below to find specific repository records.")
left, right = st.columns([1, 2])
search_column = left.selectbox("Search in column", get_columns(conn))
search_text = right.text_input("Contains")
# Search for records that match the user's input
if search_text:
    df = search_records(conn, search_column, search_text)
# Allow users to select the minimum number of stars
minimum_stars = st.slider(
    "Minimum repository stars",
    min_value=0,
    max_value=1000,
    value=0
)
# Filter repositories based on the selected minimum stars
df = df[df["stars"] >= minimum_stars]
# sort
sort_column = st.selectbox("Sort by", df.columns)
largest_first = st.checkbox("Largest first", value=True)
df = df.sort_values(sort_column, ascending=not largest_first)
st.divider()
st.subheader("Repository Overview")
# Retrieve the total number of records in the database
total_records = count_records(conn)
# Create three columns to display repository metrics
col1, col2,col3 =st.columns(3)
col1.metric("Total Records", total_records)
col2.metric("Filtered Records", len(df))
col3.metric("Excluded Records", total_records - len(df))
# Display the number of records currently shown
st.caption(f"Showing {len(df)} of {count_records(conn)} rows")
# Display the filtered and sorted repository data
st.dataframe(df, hide_index=True)
# Close the database connection
conn.close()