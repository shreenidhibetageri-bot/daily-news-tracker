import requests
import pandas as pd
from datetime import datetime
import os
from config import API_KEY, BASE_URL


def fetch_news(country="us", category="technology"):
    params = {
        "country": country,
        "category": category,
        "apiKey": API_KEY,
        "pageSize": 5
    }

    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        print("❌ Error fetching news:", e)
        return None

    articles = data.get("articles", [])
    news_list = []

    if not articles:
        print("⚠ No articles found.")
        return None

    print("\n📰 Top Tech Headlines")
    print("-" * 50)

    for i, article in enumerate(articles, start=1):
        title = article.get("title")
        source = article.get("source", {}).get("name")
        url = article.get("url")

        print(f"{i}. {title}")
        print(f"   Source: {source}")
        print(f"   Link: {url}\n")

        news_list.append({
            "Title": title,
            "Source": source,
            "URL": url,
            "Fetched At": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

    return news_list


def save_to_csv(news):
    folder_path = "data"
    file_path = os.path.join(folder_path, "daily_tech_news.csv")

    # Create folder if it doesn't exist
    os.makedirs(folder_path, exist_ok=True)

    df = pd.DataFrame(news)

    if not os.path.isfile(file_path):
        df.to_csv(file_path, index=False)
    else:
        df.to_csv(file_path, mode='a', header=False, index=False)

    print("✅ News saved successfully to data/daily_tech_news.csv")


def main():
    print("🚀 Daily Tech News Fetcher")
    print("=" * 50)

    if API_KEY == "PASTE_YOUR_REAL_API_KEY_HERE":
        print("❌ Please add your API key in config.py")
        return

    news = fetch_news()

    if news:
        save_to_csv(news)


if __name__ == "__main__":
    main()
