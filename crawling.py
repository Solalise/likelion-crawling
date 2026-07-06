import csv
import requests
from bs4 import BeautifulSoup


url = "https://quotes.toscrape.com"
target_tag = "love"
data = []

while url:

    req = requests.get(url)
    soup = BeautifulSoup(req.text, "html.parser")

    quotes = soup.select(".quote")

    for quote in quotes:
        tags = [tag.get_text(strip=True) for tag in quote.select(".tags .tag")]

        if target_tag not in tags:
            continue

        text = quote.select_one(".text").get_text(strip=True)
        author = quote.select_one(".author").get_text(strip=True)

        author_link = quote.select_one("span a").get("href")
        author_url = "https://quotes.toscrape.com" + author_link

        author_req = requests.get(author_url)
        author_soup = BeautifulSoup(author_req.text, "html.parser")

        birth = author_soup.select_one(".author-born-date").get_text(strip=True)
        location = author_soup.select_one(".author-born-location").get_text(strip=True)

        data.append([text, author, birth, location, ", ".join(tags)])

    next_btn = soup.select_one(".next a")

    if next_btn:
        url = "https://quotes.toscrape.com" + next_btn.get("href")
    else:
        url = None

output = open("quotes.csv", "w", encoding="utf-8-sig", newline="")
writer = csv.writer(output)

writer.writerow(["명언", "저자", "생년월일", "출생지", "태그"])

for row in data:
    writer.writerow(row)

output.close()

print("CSV 저장 완료")
