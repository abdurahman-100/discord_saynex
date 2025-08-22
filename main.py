import discord
from discord.ext import commands
from model import get_class
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='', intents=intents)
@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')
@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')
@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)
@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./{attachment.filename}")
            get_class(model_path="keras_model.h5", labels_path="labels.txt", image_path=f"./{attachment.filename}")
    else:
        await ctx.send("dosya göndermeyi unuttun :(")

@bot.command()
async def allahın_isimleri(ctx):
    await ctx.send("Allah'ın 99 ismlerinden 20si:\n"
                   "1. Er-Rahman (En Merhametli)\n"
                   "2. Er-Rahim (En Bağışlayıcı)\n"
                   "3. El-Melik (Hükümdar)\n"
                   "4. El-Kuddüs (Her türlü eksiklikten uzak)\n"
                   "5. Es-Selam (Barış ve güven veren)\n"
                   "6. El-Mümin (Güven veren)\n"
                   "7. El-Müheymin (Gözeten ve koruyan)\n"
                   "8. El-Aziz (Çok güçlü)\n"
                   "9. El-Cebbar (Zorlayıcı)\n"
                   "10. El-Mutekebbir (Büyüklük taslayan)"
                   "\n11. El-Halik (Yaratan)\n"
                   "12. El-Bari (Yaratan)\n"
                   "13. El-Musavvir (Şekil veren)\n"
                   "14. El-Gaffar (Çok bağışlayan)\n"
                     "15. El-Kahhar (Her şeye gücü yeten)\n"
                     "16. El-Vahhab (Bağışlayan)\n"
                        "17. Er-Rezzak (Rızık veren)\n"
                        "18. El-Fettah (Açan)\n"
                        "19. El-Alim (Her şeyi bilen)\n"
                        "20. El-Kabid (Daraltan)\n")

bot.run("")
