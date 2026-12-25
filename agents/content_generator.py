
from config import client, MODEL

def generate_learning_content(topic: str):

    prompt = f"""
    You are EDUVANCE AI's Content Generator.

    Teach the following topic: {topic}

    Structure your explanation using:
    1. Introduction
    2. Important concepts
    3. Simple code examples where relevant
    4. Real-world applications
    5. Short summary

    Requirements:
    - Assume the student is a beginner.
    - Use simple and clear language.
    - Explain concepts step by step.
    - Keep the response concise but educational.
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.5
    )

    return response.choices[0].message.content
