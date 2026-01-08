import requests
from bs4 import BeautifulSoup
import csv
import sqlite3

BASE_URL = "https://quotes.toscrape.com"
DB_NAME = "quotes.db"
CSV_FILE = "quotes.csv"

def create_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT UNIQUE,
            author TEXT,
            tags TEXT,
            author_profile TEXT
        )
    """)
    conn.commit()
    conn.close()

def scrape_quotes(pages=10):
    quotes_data = []
    for page in range(1, pages + 1):
        url = f"{BASE_URL}/page/{page}/"
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

        quotes = soup.find_all("div", class_="quote")
        for q in quotes:
            text = q.find("span", class_="text").get_text()
            author = q.find("small", class_="author").get_text()
            tags = ", ".join([tag.get_text() for tag in q.find_all("a", class_="tag")])
            author_profile = BASE_URL + q.find("a")["href"]

            quotes_data.append((text, author, tags, author_profile))
    return quotes_data

def save_to_csv(data):
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["quote", "author", "tags", "author_profile"])
        writer.writerows(data)

def save_to_db(data):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    for item in data:
        cur.execute("""
            INSERT OR IGNORE INTO quotes (quote, author, tags, author_profile)
            VALUES (?, ?, ?, ?)
        """, item)
    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_db()
    data = scrape_quotes(10)
    save_to_csv(data)
    save_to_db(data)
    print("Scraping completed successfully.")
