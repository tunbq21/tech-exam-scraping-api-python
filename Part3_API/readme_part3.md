# Part 3: Build Your Own REST API

## Overview
This folder contains a fully functional REST API built with **FastAPI**. This API serves the book data from Part 2 and allows retrieving (GET), adding (POST), and deleting (DELETE) books.

## Main Components
- `api_server.py`: The FastAPI server containing endpoint definitions. This code includes Bonus features such as Rate Limiting (anti-spam using `slowapi`), Authorization (protected by API Key), and Logging.
- `books_with_country.json`: The JSON database file that is loaded into memory every time the API starts.
- `tests/test_api_server.py`: A Unit Test suite using `pytest` to automatically test all API features.
- `api.log`: A file storing the operation history and API errors.

## How to Run the Server
Open a terminal in this directory and run the following command:
```bash
uvicorn api_server:app --reload
```
The API will run at `http://127.0.0.1:8000`. View the Swagger UI documentation at `http://127.0.0.1:8000/docs`.

## How to Run Unit Tests
Open a terminal in this directory and run the following command:
```bash
pytest tests/test_api_server.py
```
