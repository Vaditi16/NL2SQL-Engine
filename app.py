
# from google import genai
# from sqlalchemy import create_engine, inspect
# import sqlglot
import os

from dotenv import load_dotenv
from google import genai
from sqlalchemy import create_engine, inspect
import sqlglot

# Load environment variables from .env
load_dotenv()
# ---------------------------------
# GEMINI CLIENT
# ---------------------------------

# client = genai.Client(
#     api_key="PASTE_YOUR_GEMINI_KEY_HERE"
# )
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("Gemini API key not found in .env file")

client = genai.Client(
    api_key=GEMINI_API_KEY
)

# ---------------------------------
# DATABASE CONNECTION
# ---------------------------------

# DATABASE_URL = "mysql+pymysql://root:YOUR_PASSWORD@localhost/company"

# engine = create_engine(DATABASE_URL)
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("Database URL not found in .env file")

engine = create_engine(DATABASE_URL)

# ---------------------------------
# FETCH DATABASE SCHEMA
# ---------------------------------

inspector = inspect(engine)

tables = inspector.get_table_names()

schema = ""

for table in tables:
    columns = inspector.get_columns(table)

    schema += f"\nTable: {table}\n"

    for column in columns:
        schema += f"- {column['name']} ({column['type']})\n"

# ---------------------------------
# USER INPUT
# ---------------------------------

user_prompt = input("Enter your question: ")

# ---------------------------------
# CREATE FINAL PROMPT
# ---------------------------------

final_prompt = f"""
You are an SQL expert.

Database Schema:
{schema}

User Question:
{user_prompt}

Generate ONLY SQL query.
"""

# ---------------------------------
# CALL GEMINI API
# ---------------------------------

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=final_prompt
)

sql_query = response.text

print("\nGenerated SQL:")
print(sql_query)

# ---------------------------------
# VALIDATE SQL USING SQLGLOT
# ---------------------------------

try:
    parsed = sqlglot.parse_one(sql_query)

    print("\nSQL is VALID")

except Exception as e:
    print("\nInvalid SQL")
    print(e)
