from DB.postgres import execute_query
from groq import Groq
client = Groq(api_key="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")
#----------------LLM fallback----------------
def llm_scheme_search(text: str):

    prompt = f"""
        Extract the exact government scheme name mentioned in the text.

        Text:
        {text}

        Return ONLY the scheme name.
        If no scheme is mentioned return NONE"""

    try:
        response =client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        result = response.choices[0].message.content.strip()

        if result.upper() == "NONE":
            return None

        return result

    except Exception:
        return None


# ---------------- Scheme Detection ----------------

def detect_scheme(text: str):
    query = """
        SELECT * FROM schemes
        WHERE LOWER(%s) LIKE '%' || LOWER(name) || '%'; """

    result = execute_query(query=query, params=(text,), fetch=True)
    if result:
        return result[0]
    corrected_name = llm_scheme_search(text)

    if not corrected_name:
        return None

    query = """
        SELECT * FROM schemes
        WHERE LOWER(name) LIKE LOWER(%s);
    """

    result = execute_query(
        query=query,
        params=(f"%{corrected_name}%",),
        fetch=True
    )

    if result:
        return result[0]

    return None