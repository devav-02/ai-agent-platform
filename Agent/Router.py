from Agent.client import get_ai_response


def detect_intent(user_message):

    prompt = f"""
    Classify the user intent.

    Available intents:

    1. trial_booking
    2. knowledge_search
    3. general_chat

    User Message:
    {user_message}

    Return ONLY the intent name.
    """

    intent = get_ai_response(
        prompt
    )

    return intent.strip().lower()