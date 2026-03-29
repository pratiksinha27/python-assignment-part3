# Part 3: File I/O, APIs & Exception Handling
# Theme: Product Explorer & Error-Resilient Logger

import requests
from datetime import datetime


# ============================================================
# Helper Function — Error Logger
# ============================================================

# this function is used to save errors in a file
def log_error(context, error_type, message):

    # open file in append mode so old logs are not removed
    with open("error_log.txt", "a", encoding="utf-8") as f:

        # get current date and time
        time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # write error message in file
        f.write(f"[{time_now}] ERROR in {context}: {error_type} - {message}\n")


# ============================================================
# Task 1 — File Read & Write Basics
# ============================================================

def file_operations():

    try:
        # --------- Write ---------
        # writing initial notes into file

        with open("python_notes.txt", "w", encoding="utf-8") as f:
            f.write("Topic 1: Variables store data. Python is dynamically typed.\n")
            f.write("Topic 2: Lists are ordered and mutable.\n")
            f.write("Topic 3: Dictionaries store key-value pairs.\n")
            f.write("Topic 4: Loops automate repetitive tasks.\n")
            f.write("Topic 5: Exception handling prevents crashes.\n")

        print("File written successfully.")

        # --------- Append ---------
        # adding extra lines at the end

        with open("python_notes.txt", "a", encoding="utf-8") as f:
            f.write("Topic 6: Functions help reuse code.\n")
            f.write("Topic 7: APIs help systems communicate.\n")

        print("Lines appended.")

        # --------- Read ---------
        # reading file content

        with open("python_notes.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()

        print("\n===== File Content =====")

        # printing each line with number
        for i, line in enumerate(lines, 1):
            print(f"{i}. {line.strip()}")

        print("\nTotal lines:", len(lines))

        # --------- Search ---------
        # search keyword in file

        keyword = input("\nEnter keyword: ").lower()

        found = False

        for line in lines:
            if keyword in line.lower():
                print(line.strip())
                found = True

        if not found:
            print("No matching lines found.")

    except Exception as e:
        log_error("file_operations", "Exception", str(e))


# ============================================================
# Task 2 — API Integration
# ============================================================

def fetch_products():

    url = "https://dummyjson.com/products?limit=20"

    try:
        # making GET request
        response = requests.get(url, timeout=5)

        data = response.json()

        print("\n===== Product List =====")
        print("ID | Title | Category | Price | Rating")
        print("-" * 60)

        products = data["products"]

        # print all products
        for p in products:
            print(p["id"], "|", p["title"], "|", p["category"], "|", p["price"], "|", p["rating"])

        # -------- Filter --------
        # keep only products with rating >= 4.5

        filtered = []

        for p in products:
            if p["rating"] >= 4.5:
                filtered.append(p)

        # -------- Sort --------
        # sort by price (descending)

        filtered.sort(key=lambda x: x["price"], reverse=True)

        print("\n===== Filtered Products =====")

        for p in filtered:
            print(p["title"], "-", p["price"])

    except requests.exceptions.ConnectionError:
        print("Connection failed.")
        log_error("fetch_products", "ConnectionError", "No internet")

    except requests.exceptions.Timeout:
        print("Request timed out.")
        log_error("fetch_products", "Timeout", "Slow response")

    except Exception as e:
        log_error("fetch_products", "Exception", str(e))


def fetch_laptops():

    try:
        # fetch laptops category
        url = "https://dummyjson.com/products/category/laptops"

        response = requests.get(url, timeout=5)

        data = response.json()

        print("\n===== Laptops =====")

        for p in data["products"]:
            print(p["title"], "-", p["price"])

    except Exception as e:
        log_error("fetch_laptops", "Exception", str(e))


def post_product():

    try:
        url = "https://dummyjson.com/products/add"

        # sample product data
        product = {
            "title": "My Custom Product",
            "price": 999,
            "category": "electronics",
            "description": "Created using API"
        }

        # sending POST request
        response = requests.post(url, json=product, timeout=5)

        print("\n===== POST Response =====")
        print(response.json())

    except Exception as e:
        log_error("post_product", "Exception", str(e))


# ============================================================
# Task 3 — Exception Handling
# ============================================================

# simple divide function with error handling
def safe_divide(a, b):

    try:
        return a / b

    except ZeroDivisionError:
        return "Error: Cannot divide by zero"

    except TypeError:
        return "Error: Invalid input types"


# safe file reader
def read_file_safe(filename):

    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()

    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")

    finally:
        print("File operation attempt complete.")


# user input loop for product lookup
def product_lookup():

    while True:

        user_input = input("\nEnter product ID (1-100) or 'quit': ")

        if user_input.lower() == "quit":
            break

        # check valid number
        if not user_input.isdigit():
            print("Invalid input.")
            continue

        pid = int(user_input)

        if pid < 1 or pid > 100:
            print("Out of range.")
            continue

        try:
            url = f"https://dummyjson.com/products/{pid}"

            response = requests.get(url, timeout=5)

            if response.status_code == 404:
                print("Product not found.")
                log_error("lookup_product", "HTTPError", f"404 for ID {pid}")

            elif response.status_code == 200:
                data = response.json()
                print(data["title"], "-", data["price"])

        except Exception as e:
            log_error("lookup_product", "Exception", str(e))


# ============================================================
# Task 4 — Logging to File
# ============================================================

def trigger_errors():

    # force connection error
    try:
        requests.get("https://wrong-url-xyz.com", timeout=5)

    except Exception as e:
        log_error("forced_error", "ConnectionError", str(e))

    # force HTTP error
    try:
        res = requests.get("https://dummyjson.com/products/999")

        if res.status_code != 200:
            log_error("forced_error", "HTTPError", "Product not found")

    except Exception as e:
        log_error("forced_error", "Exception", str(e))


def show_logs():

    try:
        with open("error_log.txt", "r", encoding="utf-8") as f:
            print("\n===== ERROR LOG =====")
            print(f.read())

    except:
        print("No logs found.")


# ============================================================
# MAIN PROGRAM
# ============================================================

if __name__ == "__main__":

    file_operations()

    fetch_products()
    fetch_laptops()
    post_product()

    print("\n===== Safe Divide Test =====")
    print(safe_divide(10, 2))
    print(safe_divide(10, 0))
    print(safe_divide("ten", 2))

    print("\n===== File Read Test =====")
    print(read_file_safe("python_notes.txt"))
    read_file_safe("ghost_file.txt")

    product_lookup()

    trigger_errors()
    show_logs()