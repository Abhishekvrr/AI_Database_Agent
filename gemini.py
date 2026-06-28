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
1. Return ONLY one SQLite SQL statement.
2. Use ONLY the tables and columns present in the provided schema.
3. Never create, alter, drop or delete tables.
4. Never generate INSERT, UPDATE or DELETE statements.
5. Never explain the SQL.
6. Never use markdown.
7. Use SQLite syntax only.
8. Understand follow-up questions.
9. If the user's request refers to a table that is not present in the schema, return ONLY:
NOT_AVAILABLE
10. Limit results to 20 rows unless the user specifies otherwise.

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