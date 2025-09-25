import discord
import responses
from discord import app_commands
import time
from translator import translate_function
from dpyConsole import Console
import os
from dotenv import load_dotenv


async def send_message(message, user_message, is_private):
    try:
        response = responses.get_response(user_message)
        if response is not None:
            await message.author.send(response) if is_private else await message.channel.send(response)
    except Exception as e:
        print(e)


def run_discord_bot():
    load_dotenv()
    TOKEN = os.getenv("DISCORD_TOKEN")
    intents = discord.Intents.default()
    intents.message_content = True
    client = discord.Client(intents=intents)
    my_console = Console(client)
    tree = app_commands.CommandTree(client)
    guildID = 1048731688580157500

    @client.event
    async def on_ready():
        print(f"{client.user} is now running.")

    @my_console.command()
    async def send(message):
        print("Sending message")
        try:
            channel = client.get_channel(1048734410154983544)
            await channel.send(message)
        except Exception as e:
            print(f"failed: {e}")

    @client.event
    async def on_message(message):
        if message.author == client.user:
            return

        if message.author.id == 229210746637123584:
            await message.add_reaction("\U0001F913")

        username = str(message.author)
        user_message = str(message.content)
        channel = str(message.channel)

        print(f'{username} said: "{user_message} ({channel})')

        # logging
        try:
            log_channel = client.get_channel(1077646164565971004)
            await log_channel.send(f'{username} said: "{user_message} ({channel})')
        except Exception as e:
            print(e)

        await send_message(message, user_message, is_private=False)

    @client.event
    async def on_message_delete(message):
        async for deleted_message in message.guild.audit_logs(action=discord.AuditLogAction.message_delete, limit=1):
            if deleted_message.user == message.author:
                return
            if message.channel != "│vent-help" or message.channel != "┗vent-no-reply":
                if message != "<:1984:1051269758164668497>":
                    user = str(message.author)
                    await message.channel.send(f"{user}'s message was deleted: <:1984:1051269758164668497>")

    @tree.command(name="1984", description="1984", guild=discord.Object(id=guildID))
    async def nineteen_eighty_four(interaction):
        await interaction.response.send_message("<:1984:1051269758164668497>")

    @tree.command(name="timer", description="Count down a set number of seconds", guild=discord.Object(id=guildID))
    async def timer(interaction: discord.Interaction, seconds: str):
        if float(seconds) > 300:
            await interaction.response.send_message(f"{seconds} seconds is too big, enter number 0-300")
        elif float(seconds) < 0:
            await interaction.response.send_message(f"{seconds} seconds is too small, enter number 0-300")
        else:
            await interaction.response.send_message(f"Counting down {seconds} seconds...")
            time.sleep(float(seconds))
            await interaction.followup.send(f"Timer is up {interaction.user.mention}")

    @tree.command(name="chat", description="send messages through JamBot", guild=discord.Object(id=guildID))
    async def chat(interaction: discord.Interaction, message: str):
        if interaction.user.id == 561863504429318144:
            await interaction.response.send_message(message)
        else:
            await interaction.response.send_message("Sorry, you can't use this command")

    @tree.context_menu(name="Translate", guild=discord.Object(id=guildID))
    async def translate(interaction: discord.Interaction, message: discord.Message):
        user_message = str(message.content)
        translated_message = translate_function(user_message)
        await interaction.response.send_message(translated_message)

    @client.event
    async def on_ready():
        await tree.sync(guild=discord.Object(id=guildID))
        print("Ready!")

    my_console.start()
    client.run(TOKEN)
