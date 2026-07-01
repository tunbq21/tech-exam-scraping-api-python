from fastapi import FastAPI, HTTPException, Query, Header, Depends, Request
from pydantic import BaseModel
from typing import List, Optional
import json
import os
import logging
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("api.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

limiter = Limiter(key_func=get_remote_address)

app = FastAPI()
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

DATABASE_FILE_PATH = os.path.join(os.path.dirname(__file__), "../Part2/books_with_country.json")

class Book(BaseModel):
    title: str
    price: str
    availability: str
    product_page_link: str
    star_rating: int
    publisher_country: str

books_inventory_database = []

@app.on_event("startup")
def load_data():
    global books_inventory_database
    if os.path.exists(DATABASE_FILE_PATH):
        with open(DATABASE_FILE_PATH, "r", encoding="utf-8") as f:
            try:
                books_inventory_database = json.load(f)
                logger.info(f"Loaded {len(books_inventory_database)} books from database.")
            except json.JSONDecodeError as e:
                logger.error(f"Failed to parse JSON file: {e}")
                books_inventory_database = []
    else:
        logger.warning(f"Data file {DATABASE_FILE_PATH} not found. Starting with empty database.")
        books_inventory_database = []

def save_data():
    try:
        with open(DATABASE_FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(books_inventory_database, f, indent=4)
        logger.info("Successfully saved database to file.")
    except Exception as e:
        logger.error(f"Error saving data: {e}")

def verify_api_key(x_api_key: str = Header(default=None)):
    if x_api_key != "secret-token-123":
        logger.warning(f"Unauthorized access attempt with key: {x_api_key}")
        raise HTTPException(status_code=401, detail="Invalid or missing API Key")
    return x_api_key

@app.get("/books", response_model=List[dict])
@limiter.limit("60/minute")
def get_books(request: Request, country: Optional[str] = Query(None, description="Filter by country")):
    logger.info(f"GET /books endpoint accessed. Filter country: {country}")
    if country:
        filtered_books = [book for book in books_inventory_database if book.get("publisher_country", "").lower() == country.lower()]
        return filtered_books
    return books_inventory_database

@app.post("/books", response_model=Book, status_code=201, dependencies=[Depends(verify_api_key)])
@limiter.limit("10/minute")
def add_book(request: Request, book: Book):
    logger.info(f"POST /books endpoint accessed for title: {book.title}")
    for existing_book in books_inventory_database:
        if existing_book["title"].lower() == book.title.lower():
            logger.warning(f"Failed to add book: '{book.title}' already exists.")
            raise HTTPException(status_code=400, detail="Book with this title already exists")
    book_dictionary_format = book.model_dump()
    books_inventory_database.append(book_dictionary_format)
    save_data()
    logger.info(f"Successfully added new book: {book.title}")
    return book_dictionary_format

@app.delete("/books/{title_id}", dependencies=[Depends(verify_api_key)])
@limiter.limit("10/minute")
def delete_book(request: Request, title_id: str):
    logger.info(f"DELETE /books endpoint accessed for title: {title_id}")
    global books_inventory_database
    book_found = False
    new_books_inventory_database = []
    for book in books_inventory_database:
        if book["title"].lower() == title_id.lower():
            book_found = True
        else:
            new_books_inventory_database.append(book)
    if not book_found:
        logger.warning(f"Failed to delete book: '{title_id}' not found.")
        raise HTTPException(status_code=404, detail="Book not found")
    books_inventory_database = new_books_inventory_database
    save_data()
    logger.info(f"Successfully deleted book: {title_id}")
    return {"message": f"Book '{title_id}' deleted successfully"}
