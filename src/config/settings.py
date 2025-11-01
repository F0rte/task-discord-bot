from dotenv import load_dotenv
import os


load_dotenv()


def get_bot_token() -> str:
    token = os.getenv("DISCORD_BOT_TOKEN")

    if token is None:
        raise ValueError("DISCORD_BOT_TOKEN environment not set")

    return token
