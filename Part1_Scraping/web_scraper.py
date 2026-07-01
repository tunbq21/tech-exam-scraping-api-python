import os
import csv
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BOOKS_BASE_URL = "https://books.toscrape.com/catalogue/category/books/sequential-art_5/"
PAGES_TO_SCRAPE = 3
HTML_BACKUP_DIR = "html_backup"
BOOKS_SCRAPED_DATA_CSV = "books.csv"

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

def create_backup_dir():
    if not os.path.exists(HTML_BACKUP_DIR):
        os.makedirs(HTML_BACKUP_DIR)

def get_numeric_rating(rating_class_list):
    for cls in rating_class_list:
        if cls in RATING_MAP:
            return RATING_MAP[cls]
    return 0

def scrape():
    create_backup_dir()
    extracted_book_info = []
    for page in range(1, PAGES_TO_SCRAPE + 1):
        if page == 1:
            url = urljoin(BOOKS_BASE_URL, "index.html")
        else:
            url = urljoin(BOOKS_BASE_URL, f"page-{page}.html")
        print(f"Scraping category page: {url}")
        html_response = requests.get(url)
        if html_response.status_code != 200:
            print(f"Failed to fetch {url}")
            continue
        parsed_html_content = BeautifulSoup(html_response.content, "html.parser")
        products = parsed_html_content.find_all("article", class_="product_pod")
        for product in products:
            title = product.find("h3").find("a")["title"]
            price = product.find("p", class_="price_color").text.strip()
            availability = product.find("p", class_="instock availability").text.strip()
            relative_link = product.find("h3").find("a")["href"]
            product_link = urljoin(url, relative_link)
            star_classes = product.find("p", class_="star-rating")["class"]
            star_rating = get_numeric_rating(star_classes)
            print(f"Fetching product page: {product_link}")
            prod_response = requests.get(product_link)
            if prod_response.status_code == 200:
                safe_title = "".join([c for c in title if c.isalpha() or c.isdigit() or c==' ']).rstrip()
                book_id = relative_link.split('_')[-1].split('/')[0] if '_' in relative_link else safe_title
                filename = f"{book_id}.html"
                filepath = os.path.join(HTML_BACKUP_DIR, filename)
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(prod_response.text)
            else:
                print(f"Failed to fetch product page: {product_link}")
            extracted_book_info.append({
                "Title": title,
                "Price": price,
                "Availability": availability,
                "Product Page Link": product_link,
                "Star Rating": star_rating
            })
    print(f"Saving {len(extracted_book_info)} books to {BOOKS_SCRAPED_DATA_CSV}...")
    with open(BOOKS_SCRAPED_DATA_CSV, "w", newline="", encoding="utf-8") as csvfile:
        fieldnames = ["Title", "Price", "Availability", "Product Page Link", "Star Rating"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for book in extracted_book_info:
            writer.writerow(book)
    print("Scraping completed successfully!")

if __name__ == "__main__":
    scrape()
