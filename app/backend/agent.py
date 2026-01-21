from openai import AzureOpenAI
from sql_executor import run_sql
import re
import os
from dotenv import load_dotenv


# -----------------------------
# PROMPTS
# -----------------------------

SQL_SYSTEM_PROMPT = """
You are a senior SQL Server expert.

Generate ONE valid T-SQL SELECT query.

RULES:
- Use ONLY the tables and columns listed
- NEVER use INSERT, UPDATE, DELETE, DROP, ALTER, CREATE
- Use proper JOINs
- Return ONLY the SQL query
- No explanations
- No markdown

DATABASE SCHEMA:

vendors(vendor_id, name, category, country, created_at)
customers(customer_id, name, segment, country, created_at)
products(product_id, name, vendor_id, price)
sales(sale_id, product_id, customer_id, quantity, total_amount, sale_date)

RELATIONSHIPS:
products.vendor_id → vendors.vendor_id
sales.product_id → products.product_id
sales.customer_id → customers.customer_id
"""

EXPLAIN_SYSTEM_PROMPT = """
You are a business data analyst.
Explain the query results clearly and concisely
for a non-technical business user.
"""



# Cargar variables de entorno
load_dotenv(override=True)

AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT", "").strip()
AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT", "chat").strip()
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION", "2024-12-01-preview").strip()
AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY", "").strip()

# Validar que las variables existan
if not AZURE_OPENAI_API_KEY or not AZURE_OPENAI_ENDPOINT:
    raise ValueError("Faltan variables de entorno: AZURE_OPENAI_API_KEY o AZURE_OPENAI_ENDPOINT")

print(f"DEBUG: Endpoint -> {AZURE_OPENAI_ENDPOINT}")
print(f"DEBUG: Deployment -> {AZURE_OPENAI_DEPLOYMENT}")
print(f"DEBUG: API Version -> {AZURE_OPENAI_API_VERSION}")
# Show repr to see hidden chars
print(f"DEBUG: API Key repr -> {repr(AZURE_OPENAI_API_KEY)}")

# Crear cliente
client = AzureOpenAI(
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_key=AZURE_OPENAI_API_KEY,
    api_version=AZURE_OPENAI_API_VERSION,
)

# -----------------------------
# HELPERS
# -----------------------------

def clean_sql(text: str) -> str:
    text = text.strip()
    text = re.sub(r"```sql|```", "", text, flags=re.IGNORECASE)
    return text.strip()

# -----------------------------
# AGENT
# -----------------------------

def ask_agent(user_question: str):
    # 1️⃣ Generate SQL
    print(f"DEBUG: Using Endpoint: {client.base_url}")
    print(f"DEBUG: Requesting SQL generation...")
    sql_response = client.chat.completions.create(
        model=AZURE_OPENAI_DEPLOYMENT,
        messages=[
            {"role": "system", "content": SQL_SYSTEM_PROMPT},
            {"role": "user", "content": user_question}
        ],
        temperature=0
    )

    sql_query = clean_sql(sql_response.choices[0].message.content)

    # 2️⃣ Execute SQL
    results = run_sql(sql_query)

    if not results:
        return {
            "sql": sql_query,
            "results": [],
            "explanation": "No data was found for this query."
        }

    # 3️⃣ Explain results
    explanation_response = client.chat.completions.create(
        model=AZURE_OPENAI_DEPLOYMENT,
        messages=[
            {"role": "system", "content": EXPLAIN_SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"SQL:\n{sql_query}\n\nRESULTS:\n{results}"
            }
        ],
        temperature=0.2
    )

    return {
        "sql": sql_query,
        "results": results,
        "explanation": explanation_response.choices[0].message.content.strip()
    }