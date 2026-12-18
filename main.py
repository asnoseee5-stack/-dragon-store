
import discord
from discord import app_commands
from discord.ext import commands
import os
import json

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

WORDS = {
    "حساب": "7ساب", "نيترو": "نيتر9",
    "ديسكورد": "ديسك9رد", "شوب": "ش9ب",
    "بروجكت": "بر9جكت", "ستور": "ست9ر",
    "بوت": "ب9ت", "توكن": "ت9كن",
    "توكنات": "ت9كنات", "بروجكتات": "بر9جكتات",
    "سعر": "س3ر", "متوفر": "مت9فر",
    "شراء": "شر|ء", "اشتري": "اشtري",
    "للبيع": "للبي3", "ابيعه": "ابي3ه",
    "ينباع": "ينبا3", "اشتريه": "اشtريه",
    "سيرفر": "سيrفر", "سيرفرات": "سيrفرات",
    "بوست": "ل9ست", "بوستات": "ب9ستات",
    "نيتروهات": "نيتر9هات", "اسعار": "اس3ار",
    "دفع": "دف3", "مدفوع": "مدفو3",
    "نتفليكس": "نtفليكس", "كرديت": "كريـ7ـدت",
    "عرض": "عrض", "عروض": "عrوض",
    "خصم": "خsم", "تخفيض": "تخفيs",
    "مجاني": "مج9ني", "هدية": "هديه",
    "جائزة": "جائزه", "مسابقة": "مسابقه",
    "فائز": "فائz", "رابح": "رابـ7",
    "منتج": "منتـج", "منتجات": "منتجـات",
    "طلب": "طلـب", "طلبات": "طلبـات",
    "متاح": "متا7", "حصري": "7صري",
    "اشتراك": "اشتراk", "عضوية": "عض9يه",
    "بطاقة": "بطاkه", "رصيد": "رصيd",
    "كود": "ك9د", "أكواد": "اك9اد",
    "تفعيل": "تفعيl", "تسليم": "تسليm",
    "فوري": "ف9ري", "تواصل": "ت9اصل",
    "الخاص": "الخاs", "محدود": "محد9د",
    "لفترة": "لفتrه"
}

def تشفير(النص):
    for كلمة in sorted(WORDS, key=len, reverse=True):
        النص = النص.replace(كلمة, WORDS[كلمة])
    return النص

الإعدادات = {}

def حفظ():
    with open("config.json", "w", encoding="utf-8") as f:
        json.dump(الإعدادات, f, ensure_ascii=False)

def تحميل():
    global الإعدادات
    try:
        with open("config.json", encoding="utf-8") as f:
            الإعدادات = json.load(f)
    except FileNotFoundError:
        الإعدادات = {}

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"DRAGON STORE ONLINE: {bot.user}")

@bot.tree.command(name="تحديد_العروض", description="تحديد روم العروض")
@app_commands.checks.has_permissions(administrator=True)
async def تحديد_العروض(interaction: discord.Interaction, الروم: discord.TextChannel):
    الإعدادات[str(interaction.guild_id)] = {"عروض": الروم.id}
    حفظ()
    await interaction.response.send_message("تم تحديد روم العروض 🐉", ephemeral=True)

@bot.tree.command(name="نشر_عرض", description="نشر عرض جديد")
@app_commands.checks.has_permissions(manage_messages=True)
async def نشر_عرض(interaction: discord.Interaction, العنوان: str, التفاصيل: str, الصورة: str = ""):
    الروم_id = الإعدادات.get(str(interaction.guild_id), {}).get("عروض")
    الروم = bot.get_channel(الروم_id) if الروم_id else None
    if not الروم:
        await interaction.response.send_message("حدد روم العروض أولاً.", ephemeral=True)
        return
    embed = discord.Embed(title=تشفير(العنوان), description=تشفير(التفاصيل), color=discord.Color.blue())
    if الصورة:
        embed.set_image(url=الصورة)
    embed.set_footer(text="🐉 DRAGON STORE")
    await الروم.send(embed=embed)
    await interaction.response.send_message("تم نشر العرض بنجاح!", ephemeral=True)

@bot.tree.command(name="مسابقة", description="إرسال مسابقة للأعضاء بالخاص")
@app_commands.checks.has_permissions(administrator=True)
async def مسابقة(interaction: discord.Interaction, الرسالة: str):
    await interaction.response.defer(ephemeral=True)
    تم = 0
    فشل = 0
    for member in interaction.guild.members:
        if member.bot:
            continue
        try:
            await member.send(تشفير(الرسالة))
            تم += 1
        except discord.Forbidden:
            فشل += 1
        except discord.HTTPException:
            فشل += 1
    await interaction.followup.send(
        f"تم الإرسال: {تم}\nتعذر الإرسال: {فشل}",
        ephemeral=True
    )

@bot.tree.command(name="دخول_الصوت", description="إدخال البوت إلى روم صوتي")
@app_commands.checks.has_permissions(administrator=True)
async def دخول_الصوت(interaction: discord.Interaction, الروم: discord.VoiceChannel):
    if interaction.guild.voice_client:
        await interaction.guild.voice_client.move_to(الروم)
    else:
        await الروم.connect()
    await interaction.response.send_message("دخلت الروم الصوتي 🎵", ephemeral=True)

@bot.tree.command(name="خروج_الصوت", description="إخراج البوت من الروم الصوتي")
@app_commands.checks.has_permissions(administrator=True)
async def خروج_الصوت(interaction: discord.Interaction):
    voice = interaction.guild.voice_client
    if voice:
        await voice.disconnect()
        await interaction.response.send_message("خرجت من الروم الصوتي.", ephemeral=True)
    else:
        await interaction.response.send_message("البوت ليس في روم صوتي.", ephemeral=True)

@bot.tree.command(name="ايمبد", description="إنشاء إعلان Embed")
@app_commands.checks.has_permissions(manage_messages=True)
async def ايمبد(interaction: discord.Interaction, العنوان: str, الوصف: str, الصورة: str = ""):
    embed = discord.Embed(title=تشفير(العنوان), description=تشفير(الوصف), color=discord.Color.blue())
    if الصورة:
        embed.set_image(url=الصورة)
    embed.set_footer(text="🐉 DRAGON STORE")
    await interaction.channel.send(embed=embed)
    await interaction.response.send_message("تم إنشاء الإعلان!", ephemeral=True)

تحميل()

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN غير موجود!")

bot.run(TOKEN)
