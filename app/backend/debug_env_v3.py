
from dotenv import load_dotenv
import os
from openai import AzureOpenAI

load_dotenv()

key = os.getenv("AZURE_OPENAI_API_KEY")
deployment = "chat"
# Use the exact string from test_simple.py
full_endpoint = "https://domem-mko4xn57-swedencentral.cognitiveservices.azure.com/openai/deployments/chat/chat/completions?api-version=2025-01-01-preview"

print(f"--- Testing Full Endpoint Method ---")
client = AzureOpenAI(
    azure_endpoint=full_endpoint,
    api_key=key,
    api_version="2024-12-01-preview",
)
try:
    response = client.chat.completions.create(
        messages=[{"role": "user", "content": "Test"}],
        model=deployment,
        max_tokens=10
    )
    print("Success with Full Endpoint")
    print(response.choices[0].message.content)
except Exception as e:
    print(f"Failed with Full Endpoint: {e}")
