import requests
import csv
from bs4 import BeautifulSoup

all_books = []
page = 1

while True:
    if page == 1:
        url = "https://books.toscrape.com/catalogue/category/books/childrens_11/index.html"
    else:
        url = f"https://books.toscrape.com/catalogue/category/books/childrens_11/page-{page}.html"

    response = requests.get(url)
    soup = BeautifulSoup(response.text, "lxml")
    books = soup.select("article.product_pod")

    if not books:
        break

    for book in books:
        title = book.h3.a["title"]
        price = book.select_one("p.price_color").text.strip()
        availability = book.select_one("p.instock.availability").text.strip()
        all_books.append([title, price, availability])

    page += 1

with open("childrens_books.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Title", "Price", "In Stock"])
    writer.writerows(all_books)

print(f"Done! {len(all_books)} books saved to childrens_books.csv")