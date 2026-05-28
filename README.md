# Natural Language to SQL (NL2SQL) Engine

An AI-powered pipeline that translates natural language English questions into valid, syntactically correct SQL queries. This project leverages Google's Gemini LLM, anchored by dynamic database schema extraction and automated query validation.

## 🚀 Key Features
- **Dynamic Schema Contextualization:** Automatically inspects and extracts database metadata (tables, columns, data types) from a live MySQL instance using SQLAlchemy, eliminating hardcoded prompts.
- **Context-Aware Prompt Engineering:** Constructs dynamic LLM prompts embedding both the database schema and user intent to guide the model toward precise SQL generation.
- **Robust Output Sanitization:** Cleans LLM responses by stripping Markdown code blocks and extracting raw executable SQL text.
- **SQL Syntax Validation:** Utilizes SQLGlot to parse and validate the syntax of the generated query before any database interaction occurs, preventing malformed query execution.

## 🛠️ Tech Stack
- **Language:** Python 3.x
- **Database:** MySQL (Managed via MySQL Workbench)
- **ORM / Database Toolkit:** SQLAlchemy (Informed Schema Inspection)
- **AI Integration:** Google Gemini API
- **SQL Parsing & Validation:** SQLGlot

---

## 📐 Architecture Workflow

1. **User Input:** The user inputs a question in plain text (e.g., *"Show all employees with a salary over 50000"*).
2. **Schema Extraction:** SQLAlchemy connects to the MySQL instance and inspects the structural schema of the `company` database.
3. **Prompt Compilation:** The system dynamically injects the extracted schema and the user's question into a structured prompt.
4. **LLM Generation:** The Gemini API processes the prompt and returns a tailored SQL statement.
5. **Sanitization & Validation:** The script strips Markdown formatting and passes the raw SQL string to SQLGlot for a syntax health check.
6. **Output:** The verified SQL string is generated and prepared for secure execution.

---

## 📦 Installation & Setup

### 1. Prerequisites
Ensure you have a MySQL server running and have obtained an API key from Google AI Studio (Gemini).

### 2. Clone the Repository
```bash
git clone [https://github.com/YOUR_USERNAME/NL2SQL-Engine.git](https://github.com/YOUR_USERNAME/NL2SQL-Engine.git)
cd NL2SQL-Engine