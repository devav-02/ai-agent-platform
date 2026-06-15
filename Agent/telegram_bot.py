from telegram import Update  #import the telegram libarary
from Routes.tool_router import retrieve  #here we are tryring to impor the message of the user 
from Database.db import (  # here store the data of the user in the sqlite3
    book_trial
)
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    ContextTypes,
    filters,
)

from Agent.client import gen_ai_response  # this import handle the gen ai response after user input
user_state = {} # This is the temperory memorary

async def handle_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):

    user_id = update.effective_user.id
    user_message = update.message.text

    # ==========================
    # EXISTING BOOKING FLOW
    # ==========================

    if user_id in user_state:

        state = user_state[user_id]

        if state["step"] == "awaiting_name":

            state["name"] = user_message
            state["step"] = "awaiting_phone"

            await update.message.reply_text(
                "What is your phone number?"
            )

            return

        elif state["step"] == "awaiting_phone":

            state["phone"] = user_message
            state["step"] = "awaiting_date"

            await update.message.reply_text(
                "What date would you like?"
            )

            return

        elif state["step"] == "awaiting_date":

            state["booking_date"] = user_message
            state["step"] = "awaiting_time"

            await update.message.reply_text(
                "What time would you like?"
            )

            return

        elif state["step"] == "awaiting_time":

            name = state["name"]
            phone = state["phone"]
            booking_date = state["booking_date"]
            booking_time = user_message

            book_trial(
                name,
                phone,
                booking_date,
                booking_time
            )

            del user_state[user_id]

            await update.message.reply_text(
                "Trial booked successfully ✅"
            )

            return

    # ==========================
    # NEW MESSAGE ROUTER
    # ==========================

    result = retrieve(
        user_message
    )

    print(result)

    # START TRIAL

    if result["action"] == "START_TRIAL":

        user_state[user_id] = {
            "step": "awaiting_name"
        }

        await update.message.reply_text(
            "What is your name?"
        )

        return

    # SEARCH

    elif result["action"] == "SEARCH":

        ai_response = gen_ai_response(
            user_message
        )

        await update.message.reply_text(
            ai_response
        )

        return

    # CHAT

    elif result["action"] == "CHAT":

        ai_response = gen_ai_response(
            user_message
        )

        await update.message.reply_text(
            ai_response
        )

        return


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