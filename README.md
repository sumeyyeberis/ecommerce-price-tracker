# E-Commerce Price Tracker: Automated Data Pipeline

## Overview
This project is an automated, end-to-end data extraction pipeline built with Python. It continuously scrapes product pricing data from an e-commerce sandbox environment (`books.toscrape.com`) and persists the historical data into a local relational SQLite database. 

The primary objective of this project is to demonstrate foundational skills in web scraping, DOM parsing, data transformation, and SQL database management—core components of modern data engineering and business intelligence workflows.

## Target Data
* **Current Target:** *Life, the Universe and Everything (Hitchhiker's Guide to the Galaxy, #3)*
* **Data Points Extracted:** Product Title, Current Price, Timestamp
* **Source:** [Books to Scrape](https://books.toscrape.com/)

## Technologies Used
* **Python 3.x:** Core programming language.
* **BeautifulSoup4 (bs4):** For parsing raw HTML and extracting specific DOM nodes.
* **Requests:** For handling HTTP GET requests and mimicking browser headers.
* **SQLite3:** Built-in SQL engine used for lightweight, relational data storage without the overhead of a dedicated server.

## Project Architecture
1. **Data Extraction (`main.py`):** Initiates an HTTP request to the target URL, parses the HTML response, and isolates the product title and price tags.
2. **Data Transformation:** Cleans the raw text data by stripping out currency symbols and formatting the string into a strict floating-point number for mathematical consistency.
3. **Data Loading:** Connects to a local SQLite database (`price_tracker.db`). It executes an `INSERT` SQL query to log the new numeric data point alongside an automatically generated timestamp.
4. **Data Retrieval (`read_data.py`):** Executes a `SELECT` query to fetch the historical price logs from the database and print them cleanly to the terminal.

## Installation & Setup

1. **Clone the repository:**
   ```
   git clone [https://github.com/sumeyyeberis/ecommerce-price-tracker.git](https://github.com/sumeyyeberis/ecommerce-price-tracker.git)
   cd ecommerce-price-tracker
    ```
2. Install the required dependencies:
    ```
    pip install -r requirements.txt
    ```
3. Run the scraper (Extract & Load):
Execute this command to scrape the latest price and log it into the database.
    ```
    python main.py
    ```
4. View the data (Retrieve):
Execute this command to view your historical database logs.
    ```
    python read_data.py
    ```