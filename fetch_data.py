"""
fetch_data.py - Week 8: get data from an API and save it as DATA/raw.csv.

Run it:  python fetch_data.py
"""
# Import the libraries needed for data collection and processing
from pathlib import Path

import pandas as pd
import requests

# Specify the GitHub API URL for OWASP repositories
URL = "https://api.github.com/orgs/OWASP/repos"
# Request up to 100 repository records from the API
PARAMS = {"per_page": 100}
RECORDS_KEY = None                # the key that holds the list of records (None if the reply is already a list)
# Rename the stars column to make it easier to understand
RENAME = {
    "stargazers_count" : "stars",
}                       # ugly column name -> short column name
KEEP = ["name", "full_name", "description", "language", "stars", "forks_count", "open_issues", "size"]
# Specify the columns that must contain values                        
MUST_HAVE = ["name", "stars"]                    
# Define the file path where the CSV data will be saved
RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"


def get_data(url, params):
    """Ask the API for data. Returns the JSON reply, or None if something went wrong."""
    try:
# Send a request to the API with a 15-second timeout
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status() 
# Convert the API response into Python data         
        return response.json()
# Handle API request errors and display an error message
    except requests.RequestException as error:
        print("Could not get the data:", error)
        return None


def make_table(data, records_key):
    """Turn the JSON reply into a pandas table."""
# Extract the repository records from the API response
    records = data[records_key] if records_key else data
    return pd.json_normalize(records, sep="_")      # nested {"a": {"b": 1}} becomes column a_b


def tidy_data(df):
    """Rename, keep and clean the columns."""
    df = df.rename(columns=RENAME)
# Keep only the columns required for the application
    df = df[KEEP]
# Remove records with missing names or star values
    df = df.dropna(subset=MUST_HAVE)
# Return the cleaned DataFrame
    return df

def save_data(df, path):
    """Save the table as a CSV file."""
# Create the data folder if it does not exist
    path.parent.mkdir(exist_ok=True)
# Save the cleaned data as a CSV file without the DataFrame index
    df.to_csv(path, index=False)
# Display the number of records saved and the file location
    print(f"Saved {len(df)} rows to {path}")

# Only run the data collection process when this file is executed directly
if __name__ == "__main__":
# Retrieve repository data from the GitHub API
    data = get_data(URL, PARAMS)
# Continue processing if data was successfully retrieved
    if data is not None:
# Convert the retrieved data into a DataFrame
        table = make_table(data, RECORDS_KEY)
# Clean and prepare the repository data
        table = tidy_data(table)
# Display the first five records for inspection
        print(table.head())
# Save the processed repository data to the CSV file
        save_data(table, RAW_FILE) 