from groq import Groq
from dotenv import load_dotenv
import os
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_explanation(verdict: dict, user_text: str) -> str:

    p= f"""
You are explaining a system decision to a citizen so be very careful of your decision.
User input:
"{user_text}"
System decision:
Status: {verdict["status"]}
Category: {verdict["category"]}
Confidence: {verdict["confidence_score"]}
Severity: {verdict["severity_level"]}

Explain clearly:
1. What this means
2. Why the system classified it this way
3. What the user should do next

Keep it simple and calm.
Also do not add extra words to discombulate the user.
Do not invent laws.
Do not hallucinate details.
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": p}],
            temperature=0.3
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        print("Explanation failed:", e)
        return "Unable to generate explanation at the moment."
