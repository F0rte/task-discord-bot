class CommandHandler:
    def __init__(self):
        pass

    async def handle_health_check(self, message):
        """
        コマンド: `^health`
        """
        if message.content.strip() == "^health":
            await message.channel.send("health ok!")

    async def handle_setup_command(self, message):
        """
        コマンド: `^setup`
        """
        if message.content.strip() == "^setup":
            await message.channel.send("completed setup")
