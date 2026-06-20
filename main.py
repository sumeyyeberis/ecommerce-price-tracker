import requests
from bs4 import BeautifulSoup
import sqlite3

url = "https://books.toscrape.com/catalogue/life-the-universe-and-everything-hitchhikers-guide-to-the-galaxy-3_189/index.html"
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.content, "html.parser")

title_tag = soup.find("h1")
title = title_tag.text.strip() if title_tag else "Title not found"

price_tag = soup.find("p", {"class": "price_color"})
price_text = price_tag.text.strip() if price_tag else "0"

price_numbers = ''.join(char for char in price_text if char.isdigit() or char == '.')
price_float = float(price_numbers)

print("--- Web Scraping Results ---")
print("Book Title:", title)
print("Price (Numeric):", price_float)

conn = sqlite3.connect("price_tracker.db")
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS prices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_title TEXT,
        price REAL,
        date_checked TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
''')

cursor.execute("INSERT INTO prices (book_title, price) VALUES (?, ?)", (title, price_float))

conn.commit()
conn.close()

print("\n Data successfully saved to the SQL database!")