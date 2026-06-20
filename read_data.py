import sqlite3
import sys 

sys.stdout.reconfigure(encoding='utf-8')

conn = sqlite3.connect("price_tracker.db")
cursor = conn.cursor()

query = "SELECT id, book_title, price, date_checked FROM prices"

print("--- Fetching Data from SQLite ---")
try:
    cursor.execute(query)
    rows = cursor.fetchall()

    for row in rows:
        db_id = row[0]
        title = row[1]
        price = row[2]
        date = row[3]
        print(f"ID: {db_id} | Product: {title} | Price: ${price} | Checked At: {date}")

except sqlite3.Error as e:
    print(f"A database error occurred: {e}")

finally:
    conn.close()