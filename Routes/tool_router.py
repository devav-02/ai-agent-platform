from Agent.Router import detect_intent

from tools.mind_tool import(
    start_trial_booking
)

from tools.chating_tool import (
    general_chat
)


def retrieve(user_message):

    intent = detect_intent(
        user_message
    )

    if intent == "trial_booking":

        return start_trial_booking()

    elif intent == "knowledge_search":

        return {
            "action": "SEARCH"
        }
    else:
        
        return {
        "action": "CHAT"
        }