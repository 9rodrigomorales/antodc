
import discord
from discord.ext import commands, tasks
import time
import datetime

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)
tiempo_inicio = None

ID_CANAL = Enter your server ID here

@tasks.loop(minutes=5)
async def reporte_automatico():
    canal = bot.get_channel(ID_CANAL)
    if canal and tiempo_inicio is not None:
        segundos = int(time.time() - tiempo_inicio)
        tiempo = str(datetime.timedelta(seconds=segundos))
        await canal.send(f"Llevo encendido: **{tiempo}**")

@bot.event
async def on_ready():
    global tiempo_inicio
    if tiempo_inicio is None:
        tiempo_inicio = time.time()
    print(f"¡Bot encendido como {bot.user}!")
    
    if not reporte_automatico.is_running():
        reporte_automatico.start()

@bot.command()
async def uptime(ctx):
    segundos = int(time.time() - tiempo_inicio)
    tiempo = str(datetime.timedelta(seconds=segundos))
    await ctx.send(f"Llevo encendido: **{tiempo}**")

bot.run("Put your token here")
