import discord
from dotenv import load_dotenv
import os

load_dotenv()
bot_token = os.getenv("DISCORD_BOT_TOKEN")

if bot_token is None:
    raise ValueError("DISCORD_BOT_TOKEN environment variable not set")

intents = discord.Intents().default()
intents.message_content = True

client = discord.Client(intents=intents)


@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith("$hello"):
        await message.channel.send("Hello World!")


client.run(bot_token)
