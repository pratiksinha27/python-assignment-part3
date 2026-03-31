# Python Assignment - Part 3

**Student ID:** BITSoM_BA_2511504

---

## File I/O, APIs & Exception Handling

This assignment demonstrates the use of file handling, API integration, and exception handling in Python.
The program is designed as a command-line **Product Explorer system** that fetches product data, processes it, and handles errors safely.

---

## Task Breakdown

### Task 1 — File Read & Write Basics

* Writes student notes to a file using write mode
* Appends additional lines using append mode
* Reads file content with line numbering
* Counts total number of lines
* Searches for a keyword (case-insensitive)

---

### Task 2 — API Integration

* Fetches product data from DummyJSON API
* Displays product details in table format
* Filters products with rating ≥ 4.5
* Sorts filtered products by price (descending)
* Fetches products from laptops category
* Sends a POST request to simulate product creation

---

### Task 3 — Exception Handling

* Implements safe division with error handling
* Reads files safely using try-except-finally
* Validates user input in a loop
* Handles API errors (ConnectionError, Timeout, Exception)
* Prevents program crashes

---

### Task 4 — Logging System

* Logs errors to a file with timestamp
* Handles connection and HTTP errors
* Uses append mode to store logs
* Displays log file content after execution

---

## Concepts Used

* **File Handling**: `open()`, read, write, append
* **API Handling**: `requests.get()`, `requests.post()`
* **Exception Handling**: `try`, `except`, `finally`
* **Loops**: `while`, `for`
* **Conditionals**: `if`, `elif`, `else`
* **Data Structures**: Lists, Dictionaries
* **Input Validation**: Manual checking of user input

---

## Files Included

* `part3_api_files.py` — main program
* `python_notes.txt` — file created and used in Task 1
* `error_log.txt` — log file generated in Task 4

---

## Requirements

* Python 3.x
* requests library

Install using:

```id="u09z34"
pip install requests
```

---

## How to Run

1. Open the file `part3_api_files.py` in VS Code or any Python IDE
2. Run the program
3. Follow the instructions displayed in the terminal

---

## Output

The program will display:

* File read/write results
* Product data from API
* Filtered and sorted product list
* Laptop category products
* POST request response
* Safe division results
* File reading results
* User input validation output
* Error logs with timestamps

---

## Notes

* API used: https://dummyjson.com
* This is a test API, data is not stored permanently
* All outputs are visible when the program is executed

---

## Author

**Pratik Sinha**
