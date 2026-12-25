
from config import client, MODEL

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {
            "role": "user",
            "content": "Briefly explain what an AI agent is."
        }
    ],
    temperature=0.3
)

print("\nEDUVANCE AI - GROQ CONNECTION TEST")
print("=" * 40)
print(response.choices[0].message.content)
print("\nGroq connection successful!")
