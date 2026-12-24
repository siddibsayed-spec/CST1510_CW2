
# Cyber Security Dashboard

This application allows users to view, filter, analyse and manage GitHub repository records using Streamlit. It is designed for cyber security students who want to explore and analyse repository data.

**Data:** The data is collected from the GitHub API and contains information about repositories in the Python organisation, including repository names, programming languages, stars, forks and open issues.

https://api.github.com/orgs/python/repos

## Run it

Run the following commands from the CST1510_CW2 folder:

```
python -m pip install -r requirements.txt
python fetch_data.py
python load_data.py
streamlit run main.py
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and enter your API key (never upload that file).

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | Retrieves and cleans data from the API |
| `load_data.py` | Loads the data into the SQLite database |
| `main.py` | Handles user registration and login |
| `pages/` | Contains the Data, Dashboard, Manage and Ask AI pages |
| `app_model/` | Contains database, users, data management, login state and AI functions |
| `requirements.txt` | Lists the required Python libraries |
| `.gitignore` | Excludes sensitive and unnecessary files from Git |
| `tests/test_project.py` | Contains automated tests |

## Testing

Run the automated tests using:

```
python -m pytest tests/test_project.py
```

The tests check user registration, login, password security, database operations, search functionality and AI functionality using a fake client.

All 26 automated tests passed during local testing.
