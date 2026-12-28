import os
import time
import datetime
from threading import Thread
from flask import Flask
import discord
from discord.ext import commands, tasks

app = Flask('')

@app.route('/')
def home():
    return "Bot encendido"

def run():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

def keep_alive():
    t = Thread(target=run)
    t.start()

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)
tiempo_inicio = None

ID_CANAL = 1420963713120337965

@tasks.loop(minutes=5)
async def reporte_automatico():
    canal = bot.get_channel(ID_CANAL)
    if canal and tiempo_inicio is not None:
        segundos = int(time.time() - tiempo_inicio)
        tiempo = str(datetime.timedelta(seconds=segundos))
        await canal.send(f"activo desde hace: **{tiempo}**")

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
    await ctx.send(f"activo desde hace: **{tiempo}**")

keep_alive()
bot.run(os.environ['TOKEN'])
