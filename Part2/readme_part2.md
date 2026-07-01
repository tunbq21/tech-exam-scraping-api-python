# Part 2: External API Integration

## Overview
This folder contains the source code to enrich the book data scraped from Part 1 by randomly assigning a publisher country to each book using the REST Countries API.

## Main Components
- `data_enricher.py`: The script that reads data from `books.csv` (from Part 1), calls the `restcountries.com` API (with a local caching mechanism to avoid redundant calls), and assigns the countries.
- `countries_cache.json`: A local cache file storing the list of countries.
- `books_with_country.json`: The final output data file containing full book information along with the `publisher_country` column.

## How to Run
Open a terminal in this directory and run the following command:
```bash
python data_enricher.py
```
