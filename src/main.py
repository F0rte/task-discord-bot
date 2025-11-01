from bot.client import BotClient
from config.settings import get_bot_token

bot_token = get_bot_token()

client = BotClient()
client.run(bot_token)
