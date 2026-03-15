from RULE_ENGINE.rule import Rules




def evaluate_money(signal):
    allowed_fee = Rules["monetary_rules"]["application_fee"]

    if signal["type"] == "STRONG_MONEY_SIGNAL":
        if signal["amount"] > allowed_fee:
            return {
                "status": "ILLEGAL",
                "category": "OFFICIAL_FEE",
                "confidence_score": 9,
                "severity_level": "HIGH"
            }

    if signal["type"] == "WEAK_MONEY_SIGNAL":
        return {
            "status": "NEEDS_MORE_INFO",
            "category": "OFFICIAL_FEE",
            "confidence_score": 5,
            "severity_level": "MEDIUM",
            "clarification_type":"ASK_IF_FEE"
        }
    else:
        return None


def evaluate_document(signal):
    required_docs = Rules["document_rules"]["required_documents"]

    if signal["document"] in required_docs:
        return {
            "status": "LEGAL",
            "category": "DOCUMENT_REQUIREMENT",
            "confidence_score": 8,
            "severity_level": "LOW"
        }
    else:
        return {
            "status": "NEEDS_MORE_INFO",
            "category": "DOCUMENT_REQUIREMENT",
            "confidence_score": 5,
            "severity_level": "MEDIUM"
        }
    
def evaluate(signal):

    if signal["type"] in ["STRONG_MONEY_SIGNAL", "WEAK_MONEY_SIGNAL"]:
        return evaluate_money(signal)

    if signal["type"] == "DOCUMENT_SIGNAL":
        return evaluate_document(signal)

    return {
        "status": "NEEDS_MORE_INFO",
        "category": "UNKNOWN",
        "confidence_score": 3,
        "severity_level": "LOW"
    }
