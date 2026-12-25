
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

if not API_KEY:
    raise ValueError("Groq API key not found!")

client = Groq(api_key=API_KEY)

print("EDUVANCE AI connected to Groq successfully!")
