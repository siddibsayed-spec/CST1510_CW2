"""
pages/2_Dashboard.py - Week 11: numbers and charts about the data.
"""
# Exercise: Which GitHub repository has the highest number of open issues?
# Import the required libraries, functions and classes
import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login
from app_model.repository import Repository, RepositoryAnalyzer
# Configure the dashboard title and layout
st.set_page_config(page_title="Cyber Security Dashboard", layout="wide")
# Only allow logged-in users to access the dashboard
require_login()
# Display the sidebar heading and filter section
st.sidebar.title("Cyber Security")
st.sidebar.caption("Repository Analysis Portal")
st.sidebar.divider()
st.sidebar.subheader("Dashboard Filters")
# Display the dashboard heading and description
st.title("Cyber Security Dashboard")
st.markdown("##### Repository Analytics and Insights")
st.caption("Monitor repository activity, popularity and open issues using interactive charts.")
st.divider()
# Connect to the database and retrieve repository records
conn = connect_database()
df = get_all_records(conn)
# Close the database connection
conn.close()
# Display a message if the database is empty
if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

# Separate text columns from numerical columns
text_columns = list(df.select_dtypes(exclude="number").columns)
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]
# Allow users to select a category to group the data
category = st.sidebar.selectbox(
    "Group by (text column)", 
    text_columns,
    index=text_columns.index("language") if "language" in text_columns else 0
    )
# Allow users to select a numerical value to analyse
value = st.sidebar.selectbox("Measure (number column)", number_columns)

# Replace missing category values with Unknown
df[category] = df[category].fillna("Unknown")
# Retrieve and sort unique category values
choices = sorted(df[category].dropna().unique())
# Allow users to select multiple category values
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default=choices)
# Filter the data and remove missing values from the selected measure
df = df[df[category].isin(chosen)].dropna(subset=[value])

# Display a warning if no records match the selected filters
if df.empty:
    st.warning("No rows match these filters.")
    st.stop()
# Create an empty list to store repository objects
repositories =[]
# Loop through each filtered record and create a repository object
for index, row in df.iterrows():
    repo = Repository(
        row["name"],
        row["language"],
        row["stars"],
        row["forks_count"],
        row["open_issues"]
    )
    repositories.append(repo)
# Create an analyzer object to perform repository analysis
analyzer = RepositoryAnalyzer(repositories)
# Display the main repository statistics
st.subheader("Performance Overview")
# Create three columns to display the total, average and highest values
c1, c2, c3 = st.columns(3)
c1.metric("Matching Repositories", len(df), border=True)
c2.metric(f"Average {value}", round(df[value].mean(), 2), border=True)
c3.metric(f"Highest {value}", df[value].max(), border=True)
st.divider()

# Create two columns to display charts side by side
left, right = st.columns(2)
left.subheader(f"Rows per {category}")
# Display the number of repositories in each category
left.bar_chart(df[category].value_counts())
right.subheader(f"Average {value} per {category}")
# Compare the average selected value across categories
right.bar_chart(df.groupby(category)[value].mean())

st.subheader(f"Every row: {value}")
# Display the selected numerical value across repository records
st.line_chart(df[value].reset_index(drop=True))
# Additional respository analysis using classes and objects 
st.divider()
st.subheader(" Advanced Repository Analysis")
st.caption("Insights generated using Repository and RepositoryAnalyzer classes.")
# Calculate the average number of stars
average = analyzer.average_stars()
# Identify the repository with the highest number of stars
popular = analyzer.most_popular()
# Identify the repository with the highest number of open issues
top_issues = analyzer.most_open_issues()

col1, col2, col3 = st.columns(3)
col1.metric("Average stars", average if average is not None else "N/A")
if popular is not None:
    col2.metric("Most popular repository", popular.name)
    col2.write(f"stars: {popular.stars}")
else:
    col2.write("No valid star values")
if top_issues is not None:
    col3.metric("Most open issues", top_issues.name)
    col3.write(f"Open issues: {top_issues.open_issues}")
    col3.write(f"Issue category: {top_issues.issue_category()}")
else:
    col3.write("No valid open issue values")
st.caption("Issue categories represent open issue volume, not cybersecurity risk.")