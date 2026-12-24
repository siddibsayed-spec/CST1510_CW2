"""
THE CHAT COMPLETIONS API
============================
Needs a real AI_API_KEY to actually call OpenAI - the shape below is
correct and current, but this file will print a clear message and stop if
no key is set, rather than fail with a confusing error.
Run:  python 01_the_chat_completions_api.py
"""

import os

api_key = os.environ.get("AI_API_KEY")
if api_key is None:
    print("No AI_API_KEY set - showing the code shape without calling it.")
    print("""
    from openai import OpenAI

    client = OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": "You are a cyber security assistant who explains security threats in simple words ."},
            {"role": "user", "content": "Explain the risk of five failed login attempts from the same IP adress."},
        ],
    )

    print(response.choices[0].message.content)
    """)
else:
    from openai import OpenAI

    # --- 1. Create the client once, with your key -----------------------
    client = OpenAI(api_key=api_key,  base_url="https://api.groq.com/openai/v1")

    # --- 2. messages is a list of {"role": ..., "content": ...} dicts ------
    # "system" sets the assistant's behaviour. "user" is the actual question.
    # "assistant" (not used here) would be a previous reply, for a conversation.

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": "You are a cyber security assistant who explains security threats in simple words."},
            {"role": "user", "content": "Explain the risk of five failed login attempts from the same IP address."},
        ],
    )

    # --- 3. The reply text is nested - this exact path, every time -------

    print(response.choices[0].message.content)


# --- Same idea, three fields --------------------------------------------------
# Same client.chat.completions.create() call, three different user prompts.

dataset_prompt = "Summarise: 3 of 10 security records are flagged."       # AI / Data Science
log_prompt = "Explain five failed login attempts from the same IP address." # Cyber Security
status_prompt = "Suggest a security measure to prevent unauthorised access."     # IT
print(dataset_prompt, "|", log_prompt, "|", status_prompt)


# --- TRY IT ------------------------------------------------------------------
# 1. If you have a key, set AI_API_KEY and run this file for real.
# 2. Change the "system" message to describe a different assistant
#    personality and see how the reply's tone changes.
# 3. Explain, in one sentence, what the "system" role is for, versus "user".
# Answer 3:
# The system role tells the AI how it should behave and respond,
# while the user role provides the question or request
# that the AI needs to answer.