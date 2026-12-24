"""
users.py - Week 10: everything about users, now stored in the database.

generate_hash and is_valid_hash are the Week 9 functions, unchanged.
register_user and login_user keep the same shape: they return (True or False, message).
"""
# Import the libraries needed for database operations and password hashing
import sqlite3

import bcrypt


# ---- passwords (Week 9) -----------------------------------------------------

def generate_hash(password):
    """Turn a password into a bcrypt hash (returned as text)."""
# Convert the password into bytes for hashing
    byte_password = password.encode("utf-8")
# Generate a random salt to produce different hashes for identical passwords
    salt = bcrypt.gensalt()
# Hash the password using bcrypt and the generated salt
    hashed = bcrypt.hashpw(byte_password, salt)
# Convert the password hash into text for database storage
    return hashed.decode("utf-8")
def is_valid_hash(password, hashed):
    """True if the password matches the stored hash."""
# Verify whether the entered password matches the stored hash
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


# ---- SQL: create, read, update, delete -------------------------------------

def add_user(conn, username, password_hash, role="user"):
    """INSERT one user. Raises sqlite3.IntegrityError if the username is taken."""
# Create a cursor to execute SQL commands
    cur = conn.cursor()
# Insert a new user using a parameterised SQL query
    cur.execute(
        "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
        (username, password_hash, role),
    )
# Save the changes to the database
    conn.commit()


def get_user(conn, username):
    """SELECT one user: (id, username, password_hash, role), or None."""
    cur = conn.cursor()
# Retrieve the user with the specified username
    cur.execute("SELECT * FROM users WHERE username = ?", (username,))
# Return the matching user record or None
    return cur.fetchone()


def get_all_users(conn):
    """SELECT every user."""
    cur = conn.cursor()
# Retrieve all user accounts from the database
    cur.execute("SELECT * FROM users")
# Return all retrieved user records
    return cur.fetchall()
def update_role(conn, username, new_role):
    """UPDATE one user's role."""
    cur = conn.cursor()
# Update the role of the selected user
    cur.execute("UPDATE users SET role = ? WHERE username = ?", (new_role, username))
    conn.commit()


def delete_user(conn, username):
    """DELETE one user. (Without the WHERE it would delete everybody!)"""
    cur = conn.cursor()
# Delete the user with the specified username
    cur.execute("DELETE FROM users WHERE username = ?", (username,))
    conn.commit()


# ---- register and log in (Week 9, now using the database) --------------------

def register_user(conn, username, password):
    """Add a new user. Returns (True or False, a message)."""
# Remove unnecessary spaces from the beginning and end of the username
    username = username.strip()
    if username == "":
        return False, "Username cannot be empty."
# Ensure the password contains at least eight characters
    if len(password) < 8:
        return False, "Password must be at least 8 characters."
    try:
# Hash the password before storing the new user in the database
        add_user(conn, username, generate_hash(password))
# Prevent registration with a username that already exists
    except sqlite3.IntegrityError:          # the UNIQUE rule on username
        return False, "That username is already taken."
# Return a message confirming successful registration
    return True, "Registered. You can log in now."
def login_user(conn, username, password):
    """Check a username and password. Returns (True or False, a message)."""
# Retrieve the user's account from the database
    user = get_user(conn, username.strip())
# Check whether the user exists and the password is correct
    if user is not None and is_valid_hash(password, user[2]):
# Confirm successful login
        return True, "Welcome back!"
    return False, "Wrong username or password."      # same message for both problems


def migrate_users_file(conn, path):
    """Copy the users from the Week 9 users.txt into the database. Returns how many were added."""
# Check whether the existing users file is available
    if not path.exists():
        return 0
# Initialise a counter for transferred user accounts
    added = 0
# Open the existing users file for reading
    with open(path, "r") as file:
# Loop through each user record in the text file
        for line in file:
# Separate the username and stored password hash
            name, password_hash = line.strip().split(",", 1)
# Check whether the user already exists in the database
            if get_user(conn, name) is None:
# Transfer the existing user into the database
                add_user(conn, name, password_hash)
# Increase the number of transferred users
                added += 1
    return added
