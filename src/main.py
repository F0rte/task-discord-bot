from bot.client import BotClient
from dotenv import load_dotenv
import os

load_dotenv()
bot_token = os.getenv("DISCORD_BOT_TOKEN")

if bot_token is None:
    raise ValueError("DISCORD_BOT_TOKEN environment variable not set")

client = BotClient()
client.run(bot_token)
