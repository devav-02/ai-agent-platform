from Agent.telegram_bot import (
    create_bot
)

from Config.settings import (
    TELEGRAM_BOT_TOKEN
)

bot = create_bot(
    TELEGRAM_BOT_TOKEN
)

print("Bot Running...")

bot.run_polling()