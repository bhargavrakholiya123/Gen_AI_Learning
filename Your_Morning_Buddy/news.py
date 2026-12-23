
import os
import requests
from dotenv import load_dotenv
from google import genai
load_dotenv()

API_KEY = os.getenv("GNEWS_API_KEY")

def fetch_news(interest: str):
    url = "https://gnews.io/api/v4/search"

    params = {
        "q": interest,
        "lang": "en",
        "country": "in",
        "max": 5,
        "sortby": "relevance",
        "apikey": API_KEY
    }

    response = requests.get(
        url,
        params=params,
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    articles = []

    for article in data.get("articles", []):
        articles.append({
            "title": article.get("title"),
            "description": article.get("description"),
            "source": article.get("source", {}).get("name"),
            "published_at": article.get("publishedAt"),
            "url": article.get("url")
        })

    return {
        "interest": interest,
        "total_articles": len(articles),
        "articles": articles
    }

client = genai.Client()
def Get_News(interest: str):
    news = fetch_news(interest)
    prompt = (
        f"generate news card using html and tailwind css "
        f"for {news['interest']} based on this data: {news}"
    )
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt,
    )
    return interaction.output_text


