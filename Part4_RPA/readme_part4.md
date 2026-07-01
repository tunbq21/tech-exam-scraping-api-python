# Part 4: Robotic Process Automation (RPA)

## Overview
This folder contains an RPA Bot written using **Selenium**. This bot replaces human interaction to execute a sequence of processes: calling the API, filtering data, opening a browser to search on Wikipedia, and exporting a report.

## Main Components
- `rpa_automation_bot.py`: The script containing the Bot's logic. This includes Bonus features: running the browser in Headless mode and using Explicit Waits instead of static sleeps to optimize speed.
- `top_rated_books_report.xlsx`: The final Excel report containing the list of 5-star books and their corresponding Wikipedia URLs extracted by the bot.

## How to Run
**Prerequisite:** Make sure the API Server in Part 3 is currently running.
Open another terminal in this directory and run the following command:
```bash
python rpa_automation_bot.py
```
