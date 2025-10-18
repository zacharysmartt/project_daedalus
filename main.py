import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
from datetime import datetime

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

server_role = "Chimera"
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user.name} is operational!")

@bot.event
async def on_member_join(member):
    print(f'{member.name} joined the server')
    await member.send(f"Welcome to the server, {member.name}!")

@bot.event
async def on_message(message):
    print(f'Message from {message.author}: {message.content}')
    if message.author == bot.user:
        return
    
    #if message.content.startswith('hello'):
    if 'hello' in message.content:
        await message.channel.send(f'Hi there {message.author}!')
    
    await bot.process_commands(message)

@bot.event
async def on_reaction_add(reaction, user):
    print(f'{user} reacted with {reaction.message}')
    await reaction.message.channel.send('You reacted!')

@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello {ctx.author.mention}!")

@bot.command()
async def weekday(ctx):
    weekdays = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    await ctx.send(f"Today is a {weekdays[datetime.today().weekday()]}!")

@bot.command()
async def assign(ctx):
    role = discord.utils.get(ctx.guild.roles, name=server_role)
    if role:
        await ctx.author.add_roles(role)
        await ctx.send(f"{ctx.author.mention} is now assigned the {server_role} role!")
    else:
        await ctx.send("Role doesn't exist")

@bot.command()
async def remove(ctx):
    role = discord.utils.get(ctx.guild.roles, name=server_role)
    if role:
        await ctx.author.remove_roles(role)
        await ctx.send(f"{ctx.author.mention} no longer has the {server_role} role!")
    else:
        await ctx.send("Role doesn't exist")

@bot.command()
async def lizard(ctx):
    with open('lizard.gif','rb') as liz:
        await ctx.send(file=discord.File(liz))

bot.run(token, log_handler=handler, log_level=logging.DEBUG)