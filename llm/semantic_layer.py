from groq import Groq
from dotenv import load_dotenv
import os
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def detect_semantic_corruption(text: str) -> bool:
    prompt = f"""You are a strict binary classifier.
Does the following text imply unofficial payment,
bribery, favoritism or  corruption of any sort 
in a government process?
Respond with ONLY one word YES or NO.
Text:
{text}
"""

    try:
        response = client.chat.completions.create(
        model="llama-3.1-8b-instant",  
        messages=[{"role": "user", "content": prompt}],
        temperature=0
)


        result = response.choices[0].message.content.strip().upper()

        return result.startswith("YES")

    except Exception as e:
        print("Semantic detection failed:", e)
        return False
