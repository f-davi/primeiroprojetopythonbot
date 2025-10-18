import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Bot ligado! Eu sou {bot.user}')

@bot.command(name='ola')
async def ola(ctx):
    await ctx.send('Olá! Eu sou seu primeiro bot em Python. 😊')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    if 'oi' in message.content.lower():
        await message.channel.send('Oi! Tudo bem? Digite !ola para testar um comando.')
    await bot.process_commands(message)

import os
from dotenv import load_dotenv

load_dotenv ()
TOKEN = os.getenv('TOKEN')
bot.run(TOKEN)