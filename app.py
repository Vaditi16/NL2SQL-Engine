

from google import genai
from sqlalchemy import create_engine, inspect
import sqlglot

# ---------------------------------
# GEMINI CLIENT
# ---------------------------------

client = genai.Client(
    api_key="AIzaSyDWsnXYdFHVCzEzmo6kxB3oSTOBpkXoucc"
)

# ---------------------------------
# DATABASE CONNECTION
# ---------------------------------

DATABASE_URL = "mysql+pymysql://root:%40diti16_rootAU@localhost/company"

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