"""
db.py - Week 10: how the rest of the project connects to the database.
"""
# Import the libraries needed for database connection and file paths
import sqlite3
from pathlib import Path
# Define the path to the SQLite database file
DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"

# Define a function to connect to the database
def connect_database(path=DB_PATH):
    """Open the database file (it is created if it does not exist) and return the connection."""
# Create the data folder if it does not exist
    path.parent.mkdir(exist_ok=True)
# Establish and return the SQLite database connection
    return sqlite3.connect(path)