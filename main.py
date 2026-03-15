from REGEX.detect import detect_document_demands, detect_money_demands
from RULE_ENGINE.rule_engine import evaluate_document, evaluate_money
from llm.semantic_layer import detect_semantic_corruption
from LOGS.logger import logg
from llm.explain import generate_explanation
from PIPELINE.clarification import get_clarification_prompt
from core.scheme_resolver import llm_scheme_search,detect_scheme
from PIPELINE.MAIN_HAND import pipeline
#--------------------------------------------------------------------------------
def evaluate(text:str, clarification_answer:str=None):
    original_text=text
    scheme=detect_scheme(text=text)
    full_text=text
    if clarification_answer:
        clarification_answer = clarification_answer.lower()
        if any(word in clarification_answer for word in [
            "yes", "money", "cash", "pay", "payment", "bribe", "extra", "cash in hand"
        ]):
            money_signal = {"type": "STRONG_MONEY_SIGNAL", "amount": 1}
            verdict = evaluate_money(money_signal)
            return final_verdict(
                text=original_text,
                clarification_answer=clarification_answer,
                verdict=verdict
            )

    money_signal=detect_money_demands(text=full_text)
    document_signal=detect_document_demands(full_text)

    if money_signal:
        verdict=evaluate_money(money_signal)
        verdict["explanation"]=generate_explanation(verdict=verdict,user_text=full_text)
        logg({
            "input_text": text,
            "verdict": verdict
})
        if verdict and verdict["status"]!="NEEDS_MORE_INFO":
            return final_verdict(text=original_text,clarification_answer=clarification_answer,verdict=verdict)
        if money_signal["type"]=="WEAK_MONEY_SIGNAL":
            if detect_semantic_corruption(text):
                verdict= {
                    "status":"HIGH_RISK_SIGNAL",
                    "category":"UNOFFICIAL_MONETARY_DEMANDS",
                    "confidence_score":"7",
                    "severity_level":"HIGH"
                    }
                return final_verdict(original_text,clarification_answer,verdict=verdict)
        return verdict
            
                    
    
    if document_signal:
        verdict=evaluate_document(document_signal)
        if verdict["status"]!="NEEDS_MORE_INFO":
            return final_verdict(original_text,clarification_answer,verdict)
        verdict["clarification_type"]="ASK_IF_DOCUMENT_REQUIRED"
        return verdict
    if detect_semantic_corruption(full_text):
        verdict= {
                    "status":"HIGH_RISK_SIGNAL",
                    "category":"UNOFFICIAL_DOCUMENT_DEMANDS",
                    "confidence_score":"7",
                    "severity_level":"HIGH"
                    }
        return final_verdict(original_text,clarification_answer,verdict)
    verdict = {
        "status": "NEEDS_MORE_INFO",
        "category": "UNKNOWN",
        "confidence_score": 3,
        "severity_level": "LOW",
        "clarification_type": "GENERAL"
    }

    return verdict


def final_verdict(text,clarification_answer,verdict):
    if verdict["status"]!="LEGAL":
            try:
                verdict["explanation"]=generate_explanation(verdict,user_text=text)
            except Exception:
                verdict["explanation"]=fallback_explanation(verdict=verdict)
    else:
        verdict["explanation"]="No violation detected based on official schemes"
    try:
        logg({
            "original_input":text,
            "clarification_answer":clarification_answer,
            "verdict":verdict
        })
    except Exception:
        pass
    return verdict
        


def fallback_explanation(verdict):
    if verdict["status"]=="ILLEGAL":
        return "This is appearing to be not legal on terms of the official schemes"
    elif verdict["status"]=="HIGH_RISK_SIGNAL":
        return "This might invlove unofficial payment  arrangemenst , be careful and stick to official procedures"
    elif verdict["status"]=="NEED_MORE_INFO":
        return "I might need more information regarding this to provide a solution"
    return "NO VIOLATION DETECTED"


if __name__=="__main__":
    user_input= input("Please state your inquiry")
    verdict=evaluate(user_input)
    print("VERDICT:\n",verdict)
    
    if verdict["status"]=="NEEDS_MORE_INFO":
        question=get_clarification_prompt(verdict.get("clarification_type"))
        print("CLARIFICATION NEEDED",question)
        answer=input("answer")
        verdict=evaluate(user_input,clarification_answer=answer)

    print("FINAL_VERDICT",verdict)    
            

