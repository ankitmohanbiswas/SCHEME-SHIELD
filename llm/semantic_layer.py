from groq import Groq

client = Groq(api_key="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")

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
