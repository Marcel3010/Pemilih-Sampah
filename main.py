import discord
from discord.ext import commands
import os
import random
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)
@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')
@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}')
organik = ["daun", "sayur", "kulit pisang ambon", "sisa makanan", "tulang ayam", "bangkai"]
anorganik = ["plastik", "besi", "kabel", "kaca", "tisu", "kertas"]

@bot.command()
async def pilih(ctx):
    await ctx.send('Masukkan sampah')
    msg = await bot.wait_for("message")
    if msg.content in organik:
        await ctx.send("Masukkan dalam organik")
    else:
        await ctx.send("Masukkan dalam anorganik")

bot.run("Masukkan Token")