import os
from dotenv import load_dotenv
from openai import AzureOpenAI

# Cargar variables de entorno
load_dotenv()

endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT", "chat")
api_key = os.getenv("AZURE_OPENAI_API_KEY")
api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-12-01-preview")

# Validar que existan las variables
if not api_key or not endpoint:
    raise ValueError("❌ Faltan variables de entorno: AZURE_OPENAI_API_KEY o AZURE_OPENAI_ENDPOINT")

print("🔥 Probando conexión a AI Foundry...")

client = AzureOpenAI(
    api_version=api_version,
    azure_endpoint=endpoint,
    api_key=api_key,
)

try:
    response = client.chat.completions.create(
        messages=[{"role": "user", "content": "Say 'Hello!'"}],
        model=deployment,
        max_tokens=50
    )
    print("✅ Conexión exitosa!")
    print(response.choices[0].message.content)
except Exception as e:
    print(f"❌ Error: {e}")