# Web Scraping Project – CodeAlpha Data Analyst Internship

This project demonstrates automated web scraping using Python to collect structured data from a public website and convert it into a clean dataset for analysis.

## Objective
The objective of this project is to extract real-world data from a public website using Python libraries, handle data inconsistencies, clean the data, and store it in a structured CSV format for further analysis.

## Tools & Technologies Used
- Python
- Requests
- BeautifulSoup
- Pandas
- VS Code
- GitHub

## Data Source
Website: https://books.toscrape.com  
This website was chosen because it is publicly accessible and provides structured product data suitable for web scraping practice.

## Dataset Columns
- Title: Name of the book
- Price: Book price
- Rating: Star rating of the book
- Availability: Stock status
- Scraped_Date: Date when data was collected

## Approach
1. Sent HTTP requests to the target website using the Requests library.
2. Parsed HTML content using BeautifulSoup.
3. Identified relevant HTML tags and classes for data extraction.
4. Handled pagination to scrape multiple pages.
5. Stored extracted data in Python lists.
6. Converted lists into a Pandas DataFrame.
7. Cleaned price data to handle encoding issues.
8. Exported the final dataset to a CSV file.

## Challenges Faced
- Handling inconsistent data lengths while scraping multiple elements.
- Managing encoding issues with currency symbols.
- Ensuring safe extraction without script failure.

## Solutions
- Used exception handling to maintain data consistency.
- Applied string cleaning techniques before numeric conversion.
- Followed defensive coding practices to avoid runtime errors.

## Ethical Considerations
- The data was scraped from a publicly available website.
- No login or personal data was accessed.
- Scraping was performed responsibly without overloading the server.

## How to Run the Project
1. Install Python
2. Install required libraries:
   python -m pip install -r requirements.txt
3. Run the script:
   python scraper.py
4. The output file books_data.csv will be generated.

## Output
The final output is a CSV file containing structured book data ready for analysis or visualization.
