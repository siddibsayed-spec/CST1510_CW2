"""
load_data.py - Week 10: fill the database. Safe to run again.

Run it:  python load_data.py
"""
# Import the required libraries and functions
from pathlib import Path

from app_model.db import connect_database
from app_model.records import count_records, load_csv
from app_model.schema import create_user_table
from app_model.users import migrate_users_file
# Define the path to the data folder
DATA_FOLDER = Path(__file__).parent / "DATA"

# Only run the data loading process when this file is executed directly
if __name__ == "__main__":
# Establish a connection to the SQLite database
    conn = connect_database()
# Create the users table if it does not exist
    create_user_table(conn)
# Define the path to the repository CSV file
    csv_file = DATA_FOLDER / "raw.csv"
# Check if the CSV file exists before loading the data
    if csv_file.exists():
# Load the repository records from the CSV file into the database
        load_csv(conn, csv_file)
# Display the number of records loaded into the database
        print(f"Loaded {count_records(conn)} rows into the records table.")
    else:
        print("DATA/raw.csv not found - run fetch_data.py first.")
# Transfer existing user accounts from the text file into the database
    moved = migrate_users_file(conn, DATA_FOLDER / "users.txt")
# Display the number of user accounts transferred
    print(f"Moved {moved} user(s) from users.txt into the users table.")
# Close the database connection
    conn.close()
    