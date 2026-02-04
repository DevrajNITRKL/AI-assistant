import requests
import os

def get_news(topic: str):
    url = "https://newsapi.org/v2/everything"
    params = {
        "q": topic,
        "apiKey": os.getenv("NEWS_API_KEY"),
        "pageSize": 3
    }

    res = requests.get(url, params=params)

    if res.status_code != 200:
        return {
            "error": "News API request failed"
        }

    articles = res.json().get("articles", [])

    return [
        {
            "title": article["title"],
            "source": article["source"]["name"]
        }
        for article in articles[:3]
    ]
