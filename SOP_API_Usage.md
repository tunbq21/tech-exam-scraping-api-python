# Standard Operating Procedure (SOP): Book Inventory API

## 1. Overview
This SOP outlines the correct procedures for interacting with the Book Inventory REST API. The API is built using FastAPI and allows users to fetch, add, and delete books from the system. 

## 2. Base URL
- **Local Deployment:** `http://127.0.0.1:8000`
- **Docker Deployment:** `http://localhost:8000`

## 3. Authorization (Important)
All write operations (POST, DELETE) require an API Key.
- **Header Key:** `X-API-Key`
- **Header Value:** `secret-token-123`
> [!WARNING]
> Without this header, the server will return a `401 Unauthorized` error.

## 4. Rate Limiting
To prevent abuse, the API enforces rate limits on all endpoints using `slowapi` based on the client's IP address:
- **GET /books:** 60 requests per minute.
- **POST /books:** 10 requests per minute.
- **DELETE /books/{title_id}:** 10 requests per minute.

> [!NOTE]
> Exceeding these limits will result in a `429 Too Many Requests` error.

## 5. Endpoints
### 5.1 GET `/books`
Fetches the current inventory of books.
- **Query Parameters:** `country` (optional string) - Filter books by publisher country.
- **Example Request:**
```bash
curl -X GET "http://127.0.0.1:8000/books?country=USA"
```

### 5.2 POST `/books`
Adds a new book to the inventory.
- **Headers:** `X-API-Key: secret-token-123`
- **Body (JSON):**
```json
{
  "title": "New Book Title",
  "price": "£15.99",
  "availability": "In stock",
  "product_page_link": "https://example.com/book",
  "star_rating": 5,
  "publisher_country": "UK"
}
```
- **Example Request:**
```bash
curl -X POST "http://127.0.0.1:8000/books" \
     -H "X-API-Key: secret-token-123" \
     -H "Content-Type: application/json" \
     -d '{"title":"New Book","price":"£10","availability":"In stock","product_page_link":"http","star_rating":5,"publisher_country":"USA"}'
```

### 5.3 DELETE `/books/{title_id}`
Deletes a book by its exact title.
- **Headers:** `X-API-Key: secret-token-123`
- **Path Parameter:** `title_id` (The title of the book)
- **Example Request:**
```bash
curl -X DELETE "http://127.0.0.1:8000/books/New%20Book" \
     -H "X-API-Key: secret-token-123"
```

## 6. Logging and Monitoring
All API accesses, including rate limits and unauthorized attempts, are logged to `api.log` in the application directory. Administrators should monitor this file for suspicious activity.
