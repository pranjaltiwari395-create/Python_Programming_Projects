# CodeAlpha Web Scraping Project (Coding Method)
# Website: books.toscrape.com

import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

# Base URL & Headers
base_url = "https://books.toscrape.com/catalogue/page-{}.html"

headers = {
    "User-Agent": "Mozilla/5.0"
}

# Initialize Empty Lists
titles = []
prices = []
ratings = []
availability = []
scraped_dates = []

# Scraping Multiple Pages
for page in range(1, 6):   # Scraping first 5 pages
    print(f"Scraping page {page}...")

    url = base_url.format(page)
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print(f"Failed to load page {page}")
        continue

    soup = BeautifulSoup(response.text, "lxml")
    books = soup.find_all("article", class_="product_pod")

    # Extract Data Safely
    
    for book in books:
        try:
            title = book.h3.a["title"]
            price = book.find("p", class_="price_color").text
            rating = book.find("p", class_="star-rating")["class"][1]

            titles.append(title)
            prices.append(price)
            ratings.append(rating)
            availability.append("In Stock")
            scraped_dates.append(datetime.now().strftime("%Y-%m-%d"))

        except Exception as e:
            print("Skipping one book due to error:", e)

# Create DataFrame
df = pd.DataFrame({
    "Title": titles,
    "Price": prices,
    "Rating": ratings,
    "Availability": availability,
    "Scraped_Date": scraped_dates
})

# Data Cleaning
df["Price"] = (
    df["Price"]
    .str.replace("Â£", "", regex=False)
    .str.replace("£", "", regex=False)
    .astype(float)
)

# Save Dataset
df.to_csv("books_data.csv", index=False)

print("\n✅ Web scraping completed successfully!")
print(f"📊 Total records scraped: {len(df)}")