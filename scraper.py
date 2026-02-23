import requests
from bs4 import BeautifulSoup
import csv

# URL to scrape
url = 'http://quotes.toscrape.com/'

# Send a GET request to the website
response = requests.get(url)

# Check if the request was successful
if response.status_code == 200:
    # Parse the HTML content
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Find all quote elements
    quotes = soup.find_all('div', class_='quote')
    
    # Open a CSV file to write the data
    with open('quotes.csv', 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['Quote', 'Author']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        # Write the header
        writer.writeheader()
        
        # Extract and write each quote
        for quote in quotes:
            text = quote.find('span', class_='text').get_text()
            author = quote.find('small', class_='author').get_text()
            writer.writerow({'Quote': text, 'Author': author})
    
    print("Data scraped and saved to quotes.csv")
else:
    print(f"Failed to retrieve the webpage. Status code: {response.status_code}")