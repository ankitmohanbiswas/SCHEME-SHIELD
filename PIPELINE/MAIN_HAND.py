from RAG.retriever import retrieve
from RULE_ENGINE.rule_engine import evaluate
from llm.VERDICT_EXPLAINER import query_expansion,explain_verdict
#----------------------------------
def pipeline(user_text):
    
    expanded_query=query_expansion(user_text)
    
    clauses=retrieve(expanded_query)
    
    verdict=evaluate(user_text)

    expalanation=explain_verdict(verdict=verdict,clauses=clauses,text=user_text)
    return {
        "user_input": user_text,
        "expanded_query":expanded_query,
        "retrieved_clauses":clauses,
        "verdict":verdict,
        "explanation":expalanation
    }