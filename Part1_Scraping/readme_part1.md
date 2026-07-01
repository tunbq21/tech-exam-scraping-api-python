# Part 1: Web Scraping & Crawling

## Overview
This folder contains the source code for scraping book data from the website `books.toscrape.com`.

## Main Components
- `web_scraper.py`: The Python script that performs the scraping. It uses the `requests` library to fetch web pages and `BeautifulSoup` to parse HTML data.
- `books.csv`: The output file containing the extracted data (Title, Price, Availability, Product Page Link, Star Rating).
- `html_backup/`: A directory containing the raw HTML code of each visited product page. This is saved for backup and debugging purposes, as requested.

## How to Run
Open a terminal in this directory and run the following command:
```bash
python web_scraper.py
```
