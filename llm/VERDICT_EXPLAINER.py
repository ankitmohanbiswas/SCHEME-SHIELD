
from RAG.retriever import retrieve
from groq import Groq
from dotenv import load_dotenv
import os
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
def query_expansion(user_input):
    prompt=f""" take this user input and make this contextualyl accurate or optimal for 
    query expansion so that my RAG system works on better context and optimally
    {user_input}---> here is the user text
    Include possible keywords like:
    fee, charge, payment, bribe, illegal payment, processing fee
    include only the rewritten query prompt that would go as an input to the RAG system not extyra analogy
    """
    result=client.chat.completions.create(model="llama-3.1-8b-instant",
                                        messages=[{"role":"user","content":prompt}],
                                        temperature=0.2
                                        )
    expanded_q=result.choices[0].message.content.strip()
    return expanded_q

def explain_verdict(verdict,clauses,text):
    #---------------------------------------------
    prompt=f""" User complaint:
    {text}

    Relevant scheme rules:
    {clauses}

    System verdict:
    {verdict}

    Explain to the user clearly:

    1. Which rule applies
    2. Why the officer's action violates the rule

    Keep it short and direct.
    Do not explain how the AI system works.
    """
    #------------------------------------------------------
    result=client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role":"user","content":prompt}],
        temperature=0.2
        )
    return result.choices[0].message.content

expanded_query=query_expansion(user_input="They asked me for 300 for application form fee")
clauses=retrieve(expanded_query)
verdict="ILLEGAL PAYMENT"
explanation=explain_verdict(verdict,clauses,expanded_query)
print("retrieved clauses:\n",clauses)
print(explanation)