
import os
from discord import app_commands

TOKEN = os.getenv(MTU4MTEzMDM2MDQzODI2ODEyMA.GBEDSQ.0kGqwhrDAWz0-v2P6RRBocAb4Ca2MBBk-l5UUA)

intents = discord.Intents.default()
intents.members = True

class Matchmaker(discord.Client):
    def __init__(self):
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

bot = Matchmaker()

profiles = {}

@bot.event
async def on_ready():
    print(f"Matchmaker ist online: {bot.user}")

@bot.tree.command(name="profile", description="Erstelle dein Profil")
async def profile(interaction: discord.Interaction):
    profiles[interaction.user.id] = True
    await interaction.response.send_message(
        "💘 Dein Profil wurde erstellt!",
        ephemeral=True
    )

@bot.tree.command(name="match", description="Finde neue Leute")
async def match(interaction: discord.Interaction):
    others = [
        user_id for user_id in profiles
        if user_id != interaction.user.id
    ]

    if not others:
        await interaction.response.send_message(
            "Noch keine anderen Profile vorhanden!",
            ephemeral=True
        )
        return

    await interaction.response.send_message(
        "💘 Es gibt andere Leute auf der Suche nach einem Match!",
        ephemeral=True
    )

bot.run(TOKEN)
