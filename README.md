# Python Data Scraper

This is a simple web scraper that extracts quotes and their authors from http://quotes.toscrape.com/ and saves them to a CSV file.

## Requirements

- Python 3.x
- Virtual environment (recommended)

## Installation

1. Clone or download the repository.
2. Create a virtual environment: `python -m venv .venv`
3. Activate the virtual environment: `.venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`

## Usage

Run the scraper: `python scraper.py`

This will create a `quotes.csv` file with the scraped data.

## Troubleshooting

- Ensure you have an active internet connection.
- If the website is down, the script will print a failure message.
- Check that all dependencies are installed.