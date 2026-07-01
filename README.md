# Book Inventory Project

This project covers Web Scraping, Data Enrichment, REST API creation, and Robotic Process Automation (RPA).

## Folder Structure
- `Part1_Scraping/`: Contains the web scraping script `web_scraper.py`, the output data `books.csv`, and raw HTML backups in `html_backup/`.
- `Part2/`: Contains the data enrichment script `data_enricher.py` which fetches data from the REST Countries API (with local caching). Output data is saved to `books_with_country.json`.
- `Part3_API/`: Contains the FastAPI application `api_server.py`, the data file, and unit tests in `tests/test_api_server.py`.
- `Part4_RPA/`: Contains the Selenium automation bot `rpa_automation_bot.py` and the generated Excel report `top_rated_books_report.xlsx`.

---

## Execution Guide

You can run the API server (Part 3) in two ways: Standard Local Run or Docker Run. Parts 1, 2, and 4 are Python scripts designed to be executed locally.

### Prerequisites (For both methods)
Make sure you have Python 3.11+ installed, then install all required dependencies:
```bash
pip install -r requirements.txt
```

### Part 1: Web Scraping (Run Locally)
Extract book data from `books.toscrape.com`:
```bash
cd Part1_Scraping
python web_scraper.py
```
*Generates `books.csv` and the `html_backup/` folder.*

### Part 2: Data Enrichment (Run Locally)
Assign a random country to each scraped book using an external API:
```bash
cd Part2
python data_enricher.py
```
*Generates `books_with_country.json`.*

---

### Part 3: REST API Server

Choose **ONE** of the following methods to host the API.

#### Method 1: Standard Execution (Local Uvicorn)
Run the server directly on your host machine:
```bash
cd Part3_API
uvicorn api_server:app --reload
```
- API will be live at: `http://127.0.0.1:8000`
- Swagger UI Documentation: `http://127.0.0.1:8000/docs`

#### Method 2: Docker Execution (Containerized)
Run the API and a Redis cache server using Docker (Recommended for a production-like environment):
```bash
docker compose up -d --build
```
- API will be live at: `http://localhost:8000`
- Swagger UI Documentation: `http://localhost:8000/docs`
- *Note: Docker-compose uses volume mapping, so it automatically reads the `books_with_country.json` file generated in Part 2 in real-time.*
- To stop the Docker containers later, run `docker compose down`.

---

### Part 4: RPA Bot (Run Locally)
**Important:** Ensure the API (Part 3) is currently running (either via Method 1 or Method 2).
Open a new terminal and run the Selenium bot:
```bash
cd Part4_RPA
python rpa_automation_bot.py
```
*The bot runs in headless mode, calls the API to filter 5-star books, searches for them on Wikipedia, and generates `top_rated_books_report.xlsx`.*

---

## Testing & Documentation

### Running Unit Tests (Bonus)
To run the automated test suite for the API endpoints:
```bash
cd Part3_API
pytest tests/test_api_server.py
```

### Documentation of Used Mechanisms
- **Scraping:** `requests` for fetching HTML and `BeautifulSoup` for parsing.
- **API:** `FastAPI` for routing and endpoints, `pydantic` for data validation, `slowapi` for rate limiting.
- **RPA:** `selenium` for browser automation, `pandas` for Excel generation.
- **Testing:** `pytest` and `fastapi.testclient`.
- **Caching/Auth:** Implemented custom file caching for the external API and Header dependency injection for API key validation (`X-API-Key: secret-token-123`).
