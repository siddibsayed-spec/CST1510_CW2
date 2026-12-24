"""
YOUR FIRST APP
================
Not a script you run with `python` - a page you run with `streamlit run`.
Run:  streamlit run 01_your_first_app.py
"""

import streamlit as st

# --- 1. st.title, st.header, st.write - the basics ------------------

st.title("Cyber Security Dashboard")
st.header("This app monitors Cyber Security incidents.")
st.write("welcome to the dashboard.")


# --- 2. Markdown works too ------------------------------------------

st.markdown("**security Alerts**, *monitoring Active*, and `Threat detected`.")


# --- 3. st.write is the swiss-army display tool ----------------------
# It handles text, numbers, dicts, lists - almost anything - without you
# needing to pick a specific function.

st.write("Security incident summary,")
st.write({"incidents": 5, "flagged": 2})
st.write(["Malware", "Phishing", "Failed login"])


# --- 4. Every st.something() call draws one element, top to bottom -------
# Your script runs like a normal Python file, start to finish - each line
# that calls streamlit adds one more thing to the page, in order.

st.write("Monitoring network activity...")
st.write("security scan completed.")


# --- 5. Same idea, three fields ---------------------------------------------
# Same st.write() page, three audiences who never need to run any Python.

st.write("A dashboard someone can open without running any Python themselves.")  # AI / Data Science
st.write("An incident console a non-technical colleague can actually use.")       # Cyber Security
st.write("A status page anyone on the team can check, not just you.")             # IT


# --- TRY IT ------------------------------------------------------------------
# 1. Run this file with `streamlit run 01_your_first_app.py` and watch it
#    open in your browser.
# 2. Add your own st.title() and two st.write() calls below the existing ones.
# 3. Change some text and save the file - Streamlit offers to rerun. Try it.
st.title("Security incident report.")
st.write("Total security incidents: 5")
st.write("Flagged incidents: 2")

if st.button("Next"):
    st.switch_page("pages/2_Data.py")