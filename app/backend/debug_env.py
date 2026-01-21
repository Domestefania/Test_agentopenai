
from dotenv import load_dotenv
import os
from openai import AzureOpenAI

load_dotenv()

endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
key = os.getenv("AZURE_OPENAI_API_KEY")
deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT", "chat")

print(f"Endpoint: '{endpoint}'")
print(f"Key: '{key}'")
print(f"Deployment: '{deployment}'")

client = AzureOpenAI(
    azure_endpoint=endpoint,
    api_key=key,
    api_version="2024-12-01-preview",
)

try:
    response = client.chat.completions.create(
        messages=[{"role": "user", "content": "Test"}],
        model=deployment,
        max_tokens=10
    )
    print("Success")
except Exception as e:
    print(f"Error: {e}")
