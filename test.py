import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

url = "https://books.toscrape.com"
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

data = []
books = soup.find_all("article", class_="product_pod")

for book in books:
    title = book.find("h3").find("a")["title"]
    price = book.find("p", class_="price_color").get_text()
    rating = book.find("p", class_="star-rating")["class"][1]
    data.append({
        "Ном": title,
        "Үнэ": price,
        "Үнэлгээ": rating,
        "Огноо": datetime.now().strftime("%Y-%m-%d")
    })

df = pd.DataFrame(data)
df.to_csv("books.csv", index=False, encoding="utf-8-sig")
print(f"{len(df)} ном хадгалагдлаа!")