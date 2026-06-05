import requests
import csv
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0"}

all_headlines = []
page = 1

while True:
    if page == 1:
        url = "https://www.crictracker.com/cricket-news/"
    else:
        url = f"https://www.crictracker.com/cricket-news/page/{page}/"

    response = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(response.text, "html.parser")

    # All headlines are inside h3 and h4 tags that have an anchor tag inside
    headlines = soup.select("h3 a, h4 a")

    if not headlines:
        break

    for tag in headlines:
        headline = tag.text.strip()
        link = tag["href"]
        if headline and link:
            all_headlines.append([headline, link])

    print(f"Page {page} done - {len(headlines)} headlines found")

    # stop after 5 pages, remove this if you want all pages
    if page == 5:
        break

    page += 1

with open("crictracker_headlines.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Headline", "Link"])
    writer.writerows(all_headlines)

print(f"\nDone! {len(all_headlines)} headlines saved to crictracker_headlines.csv")