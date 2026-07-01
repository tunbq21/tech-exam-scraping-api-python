import csv
import json
import requests
import random
import os

SCRAPED_DATA_CSV_PATH = "../Part1_Scraping/books.csv"
ENRICHED_DATA_JSON_PATH = "books_with_country.json"
API_DATABASE_JSON_PATH = "../Part3_API/books_with_country.json"

def fetch_country_names_from_api():
    cache_file = "countries_cache.json"
    if os.path.exists(cache_file):
        print("Loading countries from local cache...")
        with open(cache_file, "r", encoding="utf-8") as f:
            return json.load(f)
    print("Fetching countries from restcountries.com...")
    try:
        response = requests.get("https://restcountries.com/v3.1/all?fields=name")
        if response.status_code == 200:
            data = response.json()
            if isinstance(data, list):
                countries = [country["name"]["common"] for country in data]
                with open(cache_file, "w", encoding="utf-8") as f:
                    json.dump(countries, f)
                return countries
    except Exception as e:
        print(f"Error fetching API: {e}")
    print("Failed to fetch valid countries. Using a fallback list.")
    return ["USA", "UK", "France", "Germany", "Japan", "Vietnam", "Canada", "Australia", "Italy", "Spain"]

def process_books():
    countries = fetch_country_names_from_api()
    books = []
    print(f"Reading books from {SCRAPED_DATA_CSV_PATH}...")
    with open(SCRAPED_DATA_CSV_PATH, mode="r", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            book = {
                "title": row["Title"],
                "price": row["Price"],
                "availability": row["Availability"],
                "product_page_link": row["Product Page Link"],
                "star_rating": int(row["Star Rating"]),
                "publisher_country": random.choice(countries)
            }
            books.append(book)
    print(f"Saving updated data to {ENRICHED_DATA_JSON_PATH}...")
    with open(ENRICHED_DATA_JSON_PATH, mode="w", encoding="utf-8") as jsonfile:
        json.dump(books, jsonfile, indent=4)
    print(f"Copying to {API_DATABASE_JSON_PATH} for the API...")
    with open(API_DATABASE_JSON_PATH, mode="w", encoding="utf-8") as jsonfile:
        json.dump(books, jsonfile, indent=4)
    print("Part 2 completed successfully!")

if __name__ == "__main__":
    process_books()
