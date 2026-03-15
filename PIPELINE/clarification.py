def get_clarification_prompt(clarification_type):
    if clarification_type == "ASK_IF_FEE":
        return "Are you referring to this amount being requested as an official application fee?"

    if clarification_type == "ASK_IF_DOCUMENT_REQUIRED":
        return "Did the officer say this document is mandatory for submission?"

    if clarification_type == "ASK_IF_SPEED_PAYMENT":
        return "Was this payment requested in exchange for faster approval?"

    return "Please provide more details."
