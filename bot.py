import os

import discord
from discord.ext import commands, tasks
import time
import datetime
# 1. ARRIBA DEL TODO (Líneas 1 en adelante): Tus imports y el código de Flask
import os
import discord
from discord.ext import commands
from threading import Thread
from flask import Flask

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

# 2. EN EL MEDIO: Todo el código que ya tenías (tu ID_CANAL, tus eventos @bot.event, comandos, etc.)
...

# 3. AL FINAL DEL TODO (Las dos últimas líneas del archivo):
keep_alive()
bot.run(os.environ['TOKEN'])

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

keep_alive()
client.run(os.environ['TOKEN'])



