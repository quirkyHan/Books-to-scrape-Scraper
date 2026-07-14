import requests
import csv
from bs4 import BeautifulSoup

with open("Data.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Title", "Price", "Rating", "desc"])

        for page in range(1, 2):
            url = f"https://books.toscrape.com/catalogue/page-{page}.html"
            response = requests.get(url)
            response.encoding = "utf-8"

            soup = BeautifulSoup(response.text, "html.parser")
            books = soup.find_all("article", class_="product_pod")

            for i in books:
                #title
                title = i.find("h3").find("a")["title"]
                
                #Desc
                desc_link = i.find("h3").find("a")["href"]

                detail_url = f"https://books.toscrape.com/catalogue/{desc_link}"
                detail_response = requests.get(detail_url)
                detail_response.encoding = "utf-8"
                
                soups = BeautifulSoup(detail_response.text, "html.parser")
                meta_desc = soups.find("meta", attrs={"name": "description"})
                desc = meta_desc["content"].strip()

                #Price
                price = i.find("p", class_="price_color").text

                #Rating
                rating_tag = i.find("p", class_="star-rating")
                rating = rating_tag["class"][1]
                
                print(title, "-", price, rating, desc)
                writer.writerow([title, price, rating, desc])