import discord


class BotClient(discord.Client):
    def __init__(self, *args, **kwargs):
        intents = kwargs.get("intents", discord.Intents.default())
        intents.message_content = True
        kwargs["intents"] = intents
        super().__init__(*args, **kwargs)

    async def on_message(self, message):
        if message.author == self.user:
            return
        if message.content.startswith("$hello"):
            await message.channel.send("Hello World!")
