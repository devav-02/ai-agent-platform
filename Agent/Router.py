def detect_intent(user_message):

    message = user_message.lower()

    trial_keywords = [
        "trial",
        "book trial",
        "free trial",
        "join gym",
        "visit gym"
    ]

    knowledge_keywords = [
        "membership",
        "price",
        "cost",
        "benefits",
        "timing",
        "hours",
        "gym plan",
        "gold",
        "silver",
        "bronze"
    ]

    for keyword in trial_keywords:
        if keyword in message:
            return "trial_booking"

    for keyword in knowledge_keywords:
        if keyword in message:
            return "knowledge_search"

    return "general_chat"


