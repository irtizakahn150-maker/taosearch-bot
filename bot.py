import discord
from discord.ext import commands
import requests
from bs4 import BeautifulSoup
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# --- Extract eBay image ---
def get_ebay_data(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")

    img = soup.find("img", {"id": "icImg"})
    title = soup.find("h1")

    img_url = img["src"] if img else None
    title_text = title.text.strip() if title else "unknown product"

    return img_url, title_text


# --- Fake “search engine layer” (Taobao replacement logic placeholder) ---
def search_similar_products(title, img_url):
    # NOTE: later we upgrade this to real Taobao scraping/API logic
    return [
        f"Similar result for: {title}",
        f"More matches based on image: {img_url[:50]}..."
    ]


@bot.command()
async def find(ctx, url):
    await ctx.send("🔍 Searching...")

    img, title = get_ebay_data(url)

    if not img:
        await ctx.send("❌ Couldn't extract product image")
        return

    results = search_similar_products(title, img)

    embed = discord.Embed(title="TaoSearch Results (Prototype)")
    embed.add_field(name="Product", value=title, inline=False)
    embed.set_image(url=img)

    for r in results:
        embed.add_field(name="Match", value=r, inline=False)

    await ctx.send(embed=embed)


bot.run(os.getenv("TOKEN"))