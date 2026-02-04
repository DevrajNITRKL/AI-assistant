from tools.weather_tool import get_weather
from tools.news_tool import get_news

def executor_agent(plan: dict):
    results = []

    for step in plan["steps"]:
        if step["tool"] == "weather":
            results.append(get_weather(step["city"]))

        if step["tool"] == "news":
            results.append(get_news(step["topic"]))

    return results
