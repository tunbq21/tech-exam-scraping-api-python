import requests
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time
import os

BOOKS_API_ENDPOINT = "http://127.0.0.1:8000/books"
EXCEL_REPORT = "top_rated_books_report.xlsx"

def fetch_books_from_api():
    print(f"Fetching books from API: {BOOKS_API_ENDPOINT}")
    try:
        response = requests.get(BOOKS_API_ENDPOINT)
        response.raise_for_status()
        books = response.json()
        print(f"Successfully fetched {len(books)} books.")
        return books
    except requests.exceptions.RequestException as e:
        print(f"Failed to fetch from API. Is the Part 3 server running? Error: {e}")
        return None

def filter_5_star_books(books):
    five_star_books = [book for book in books if book.get('star_rating') == 5]
    print(f"Filtered down to {len(five_star_books)} 5-star books.")
    return five_star_books

def setup_webdriver():
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    options.add_argument('--window-size=1920,1080')
    web_browser_driver = webdriver.Chrome(options=options)
    return web_browser_driver

def run_rpa():
    books = fetch_books_from_api()
    if books is None:
        return

    five_star_books = filter_5_star_books(books)
    if not five_star_books:
        print("No 5-star books found. Exiting.")
        return

    report_data = []

    print("Starting browser automation...")
    web_browser_driver = setup_webdriver()
    browser_wait_timeout = WebDriverWait(web_browser_driver, 10)

    try:
        for index, book in enumerate(five_star_books, 1):
            title = book['title']
            print(f"[{index}/{len(five_star_books)}] Searching Wikipedia for: {title}")
            try:
                web_browser_driver.get("https://en.wikipedia.org/")
                for attempt in range(3):
                    try:
                        wikipedia_search_input = browser_wait_timeout.until(EC.element_to_be_clickable((By.NAME, "search")))
                        wikipedia_search_input.clear()
                        wikipedia_search_input.send_keys(title)
                        wikipedia_search_input.send_keys(Keys.RETURN)
                        break
                    except Exception as e:
                        if attempt == 2:
                            raise e
                        time.sleep(1)
                browser_wait_timeout.until(EC.presence_of_element_located((By.ID, "firstHeading")))
                current_url = web_browser_driver.current_url
                if "Special:Search" in current_url or "index.php?search=" in current_url:
                    results = web_browser_driver.find_elements(By.CSS_SELECTOR, ".mw-search-result-heading a")
                    if results:
                        wiki_url = results[0].get_attribute("href")
                    else:
                        wiki_url = "No result"
                else:
                    wiki_url = current_url
            except Exception as e:
                print(f"  -> Error searching for '{title}': {e}")
                wiki_url = "Error"
            print(f"  -> Extracted URL: {wiki_url}")
            report_data.append({
                "Title": title,
                "Price": book.get('price'),
                "Publisher Country": book.get('publisher_country'),
                "Wikipedia URL": wiki_url
            })
    finally:
        web_browser_driver.quit()

    print(f"Generating Excel report: {EXCEL_REPORT}")
    report_dataframe = pd.DataFrame(report_data)
    report_dataframe.to_excel(EXCEL_REPORT, index=False)
    print("RPA process completed successfully!")

if __name__ == "__main__":
    run_rpa()
