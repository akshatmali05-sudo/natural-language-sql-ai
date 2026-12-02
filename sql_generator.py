
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_sql(question, schema):

    prompt = f"""
    You are a SQLite SQL expert.

    Database schema:
    {schema}

    User question:
    {question}

    Rules:
    - Generate only SQLite SQL.
    - Use only the tables and columns in the schema.
    - Generate SELECT queries only.
    - Do not modify or delete data.
    - Return SQL only.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    sql = response.choices[0].message.content.strip()

    return sql
