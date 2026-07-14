import requests
import csv
from bs4 import BeautifulSoup

with open("Data.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Title", "Price", "Rating"])

        for page in range(1, 2):
            url = f"https://books.toscrape.com/catalogue/page-{page}.html"
            response = requests.get(url)
            response.encoding = "utf-8"

            soup = BeautifulSoup(response.text, "html.parser")
            books = soup.find_all("article", class_="product_pod")

            for i in books:
                title = i.find("h3").find("a")["title"]
                price = i.find("p", class_="price_color").text
                rating_tag = i.find("p", class_="star-rating")
                rating = rating_tag["class"][1]
                print(title, "-", price, rating)
                writer.writerow([title, price, rating])