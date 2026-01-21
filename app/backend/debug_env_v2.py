
from dotenv import load_dotenv
import os
from openai import AzureOpenAI

load_dotenv()

key = os.getenv("AZURE_OPENAI_API_KEY")
deployment = "chat"
base_endpoint = "https://domem-mko4xn57-swedencentral.cognitiveservices.azure.com/"

print(f"--- Testing Standard Base Endpoint ---")
client = AzureOpenAI(
    azure_endpoint=base_endpoint,
    api_key=key,
    api_version="2024-12-01-preview",
)
try:
    client.chat.completions.create(
        messages=[{"role": "user", "content": "Test"}],
        model=deployment,
        max_tokens=10
    )
    print("Success with Standard Base Endpoint")
except Exception as e:
    print(f"Failed with Standard Base Endpoint: {e}")

print(f"\n--- Testing API Version 2025-01-01-preview ---")
client = AzureOpenAI(
    azure_endpoint=base_endpoint,
    api_key=key,
    api_version="2025-01-01-preview",
)
try:
    client.chat.completions.create(
        messages=[{"role": "user", "content": "Test"}],
        model=deployment,
        max_tokens=10
    )
    print("Success with 2025-01-01-preview")
except Exception as e:
    print(f"Failed with 2025-01-01-preview: {e}")

