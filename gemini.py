import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# -----------------------------
# Generate SQL with Conversation History
# -----------------------------
def generate_sql(user_question, schema, history=None):

    if history is None:
        history = []

    conversation = ""

    for msg in history[-5:]:
        conversation += f"{msg['role']}: {msg['content']}\n"

    prompt = f"""
You are an expert SQLite SQL developer.

Database Schema:

{schema}

Previous Conversation:

{conversation}

Rules:
1. Return ONLY SQL.
2. Never explain.
3. Never use markdown.
4. Use SQLite syntax only.
5. Understand follow-up questions.
6. If user says "them", "those", "their", use previous conversation.
7. Limit to 20 rows unless specified.

Current User Question:

{user_question}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    sql = response.choices[0].message.content
    sql = sql.replace("```sql", "").replace("```", "")
    return sql.strip()


# -----------------------------
# Explain Results
# -----------------------------
def explain_data(data):

    prompt = f"""
Explain the SQL result in simple English.

Data:

{data}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.3,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content