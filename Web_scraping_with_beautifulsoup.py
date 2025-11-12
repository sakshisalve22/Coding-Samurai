import requests
from bs4 import BeautifulSoup
import csv

# URL of the website to scrape
URL = "https://www.imdb.com/chart/top/"

# Send HTTP request to the webpage
response = requests.get(URL)
response.raise_for_status()  # Raises error if request fails

# Parse the HTML content using BeautifulSoup
soup = BeautifulSoup(response.text, "html.parser")

# Extract news headlines (depends on website structure)
headlines = soup.find_all('h2')

# Prepare CSV file
with open("bbc_headlines.csv", "w", newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(["Headline"])  # Header row

    # Loop through headlines and write to CSV
    for headline in headlines:
        text = headline.get_text(strip=True)
        if text:  # avoid empty rows
            writer.writerow([text])

print("[✓] Headlines scraped and saved successfully to 'bbc_headlines.csv'!")
