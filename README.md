# Web Scraping Assignment – Quotes to Scrape

## Project Description
This project scrapes quotes from https://quotes.toscrape.com using Python,
stores the data in CSV and SQLite, and displays it using a Django web application.

## Technologies Used
- Python 3
- BeautifulSoup
- Requests
- SQLite
- Django

## Folder Structure
- scraper/ : Web scraping scripts and output files
- webapp/  : Django web application
- README.md

## How to Run the Project

### Step 1: Activate Virtual Environment
Windows:
venv\Scripts\activate

### Step 2: Run Scraper
cd scraper
python scrape_quotes.py

This will generate:
- quotes.csv
- quotes.db

### Step 3: Run Django Server
cd ../webapp
python manage.py runserver

### Step 4: Open Browser
http://127.0.0.1:8000/

## Features
- Scrapes 10 pages with pagination
- Avoids duplicate records
- Stores data in CSV and SQLite
- Displays data via Django web app
