import re

money_keywords=["rupees","manage","fee","money","receipt","fund","charge","processing","charge","application","process"]
corruption_patterns = ["manage something","arrange something","extra money","something extra","personal payment","do something for them",
    "get approval faster","take care of it"]
doc_keywords=[
    "pan","birth cirtificate","document","extra","passbook","certificate"
]
#----------------------------------------------------------------------
def detect_money_demands(text:str):
    text1=text.lower()
    number_match = re.search(r'\b\d+\b', text1)
    number_context_match= any(word in text1 for word in money_keywords and corruption_patterns)

    if number_match and number_context_match:
        return {
            "type":"STRONG_MONEY_SIGNAL",
            "amount":int(number_match.group())
        }
    if number_match:
        return{ 
            "type":"WEAK_MONEY_SIGNAL",
            "amount":int(number_match.group())
        }
    return None
def detect_document_demands(t:str):
    t1=t.lower()
    document_name_match=any(word in t1 for word in doc_keywords)
    if document_name_match:
        return {
        "type":"Document_signal",
        "document":t1
        }
    return None