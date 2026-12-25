
from config import client, MODEL

def find_resources(topic: str):

    prompt = f"""
    You are EDUVANCE AI's Resource Researcher.

    Find learning resources for: {topic}

    Provide:
    1. Two official documentation resources.
    2. Two beginner-friendly tutorials.
    3. Two practice platforms.

    For each resource, provide:
    - Name
    - URL if known
    - One sentence explaining its usefulness.

    Keep the response concise.
    Never invent URLs. If uncertain, say so.
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content
