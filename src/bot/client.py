import discord
from .commands.handler import CommandHandler


class BotClient(discord.Client):
    def __init__(self, *args, **kwargs):
        intents = kwargs.get("intents", discord.Intents.default())
        intents.message_content = True
        kwargs["intents"] = intents
        super().__init__(*args, **kwargs)

        self.handler = CommandHandler()

    async def on_message(self, message):
        if message.author == self.user:
            return
        await self.handler.handle_health_check(message)
        await self.handler.handle_setup_command(message)
