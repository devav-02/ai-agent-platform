from telegram import Update
from Routes.tool_router import retrieve
from Database.db import (
    book_trial
)
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    ContextTypes,
    filters,
)

from Agent.client import (
    get_ai_response
)

user_state = {} # This is the temperory memorary

async def handle_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):

    user_id = update.effective_user.id
    user_message = update.message.text
    
    result = retrieve(
        user_message
        
    )
    print(result)

    if result["action"] == "START_TRIAL":
        user_state[user_id]={
            "step":  "awating_name"
            
        }
        await update.message.reply_text(
            "What is your Name"
        )
        return

    

    # Existing conversation state
    if user_id in user_state:

        state = user_state[user_id]

        if state["step"] == "awaiting_name":

            state["name"] = user_message
            state["step"] = "awaiting_date"

            await update.message.reply_text(
                "What date would you like?"
            )

            return

        elif state["step"] == "awaiting_date":

            name = state["name"]
            booking_date = user_message

            book_trial(
                name,
                str(user_id),
                booking_date
            )

            del user_state[user_id]

            await update.message.reply_text(
                "Trial booked successfully ✅"
            )

            return

    # Start booking flow
    if "book trial" in user_message.lower():

        user_state[user_id] = {
            "step": "awaiting_name"
        }

        await update.message.reply_text(
            "What is your name?"
        )

        return

    # Normal AI response
    ai_response = get_ai_response(
        user_message
    )

    await update.message.reply_text(
        ai_response
    )

# THIS WILL HANDLE THE BOT RESPONSE
def create_bot(token):

    app = (
        ApplicationBuilder()
        .token(token)
        .build()
    )

    app.add_handler(
        MessageHandler(
            filters.TEXT,
            handle_message
        )
    )

    return app