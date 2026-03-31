# Part 3: File I/O, APIs & Exception Handling
# Theme: Product Explorer & Error-Resilient Logger

import requests
from datetime import datetime

# ============================================================
# Helper Function — Error Logger
# ============================================================

# this function is used to store error messages in a file
# we are saving errors in a separate file so that program does not crash
# and we can check errors later if something goes wrong
def log_error(context, error_type, message):

    # open file in append mode so previous logs are not deleted
    file = open("error_log.txt", "a", encoding="utf-8")

    # get current date and time
    now = datetime.now()

    # remove milliseconds part to make it clean
    time_str = str(now).split(".")[0]

    # write formatted error message into file
    file.write("[" + time_str + "] ERROR in " + context + ": " + error_type + " - " + message + "\n")

    # close file after writing
    file.close()


# ============================================================
# Task 1 — File Read & Write Basics
# ============================================================

print("\n===== TASK 1 =====")

# -------- Write --------
# here we create a file and write initial content
# using 'w' mode will overwrite file if it already exists
file = open("python_notes.txt", "w", encoding="utf-8")

file.write("Topic 1: Variables store data. Python is dynamically typed.\n")
file.write("Topic 2: Lists are ordered and mutable.\n")
file.write("Topic 3: Dictionaries store key-value pairs.\n")
file.write("Topic 4: Loops automate repetitive tasks.\n")
file.write("Topic 5: Exception handling prevents crashes.\n")

file.close()

print("File written successfully.")

# -------- Append --------
# now we add extra lines without deleting previous content
file = open("python_notes.txt", "a", encoding="utf-8")

file.write("Topic 6: Functions help reuse code.\n")
file.write("Topic 7: APIs help systems communicate.\n")

file.close()

print("Lines appended.")


# -------- Read --------
# now we read all lines from file
file = open("python_notes.txt", "r", encoding="utf-8")

lines = file.readlines()
file.close()

print("\n===== File Content =====")

# print each line with numbering
i = 1
for line in lines:
    print(str(i) + ". " + line.strip())  # strip removes extra newline
    i = i + 1

# print total number of lines
print("Total lines:", len(lines))


# -------- Search --------
# take keyword from user and search in file
keyword = input("Enter keyword: ")

found = False  # flag to check if keyword is found

for line in lines:
    # convert both to lowercase for case-insensitive match
    if keyword.lower() in line.lower():
        print(line.strip())
        found = True

# if no match found, show message
if found == False:
    print("No matching lines found.")


# ============================================================
# Task 2 — API Integration
# ============================================================

print("\n===== TASK 2 =====")

# -------- Fetch Products --------
# we are fetching data from API and converting it into usable format
try:
    # API URL to get first 20 products
    url = "https://dummyjson.com/products?limit=20"

    # make GET request with timeout
    response = requests.get(url, timeout=5)

    # convert response into JSON format
    data = response.json()

    print("\nID | Title | Category | Price | Rating")

    # extract product list
    products = data["products"]

    # print each product details
    for p in products:
        print(p["id"], "|", p["title"], "|", p["category"], "|", p["price"], "|", p["rating"])

    # -------- Filter --------
    # here we create a new list and manually check each product rating
    # only those products are added which have rating 4.5 or higher
    filtered = []

    for p in products:
        if p["rating"] >= 4.5:
            filtered.append(p)

    # -------- Sort (manual) --------
    # we are using simple bubble sort logic to arrange products
    # highest price first (descending order)
    n = len(filtered)

    for i in range(n):
        for j in range(0, n - i - 1):
            if filtered[j]["price"] < filtered[j + 1]["price"]:
                temp = filtered[j]
                filtered[j] = filtered[j + 1]
                filtered[j + 1] = temp

    print("\nFiltered Products:")

    # print filtered and sorted products
    for p in filtered:
        print(p["title"], "-", p["price"])

# handle network-related errors
except requests.exceptions.ConnectionError:
    print("Connection failed. Please check your internet.")
    log_error("fetch_products", "ConnectionError", "No internet")

except requests.exceptions.Timeout:
    print("Request timed out. Try again later.")
    log_error("fetch_products", "Timeout", "Slow response")

# handle any other unexpected error
except Exception as e:
    print("Some error occurred.")
    log_error("fetch_products", "Exception", str(e))

# -------- Fetch Laptops --------
try:
    # API to get laptops category
    url = "https://dummyjson.com/products/category/laptops"

    response = requests.get(url, timeout=5)
    data = response.json()

    print("\nLaptops:")

    # print laptop name and price
    for p in data["products"]:
        print(p["title"], "-", p["price"])

except requests.exceptions.ConnectionError:
    print("Connection failed. Please check your internet.")
    log_error("fetch_laptops", "ConnectionError", "No internet")

except requests.exceptions.Timeout:
    print("Request timed out. Try again later.")
    log_error("fetch_laptops", "Timeout", "Slow response")

except Exception as e:
    print("Some error occurred.")
    log_error("fetch_laptops", "Exception", str(e))

# -------- POST Request --------
# this API does not actually store data, it only simulates adding product
# so it will return response but not save data permanently
try:
    # API endpoint to add new product
    url = "https://dummyjson.com/products/add"

    # data to send
    product = {
        "title": "My Custom Product",
        "price": 999,
        "category": "electronics",
        "description": "A product I created via API"
    }

    # send POST request
    response = requests.post(url, json=product, timeout=5)

    print("\nPOST Response:")
    print(response.json())

except requests.exceptions.ConnectionError:
    print("Connection failed. Please check your internet.")
    log_error("post_product", "ConnectionError", "No internet")

except requests.exceptions.Timeout:
    print("Request timed out. Try again later.")
    log_error("post_product", "Timeout", "Slow response")

except Exception as e:
    print("Some error occurred.")
    log_error("post_product", "Exception", str(e))


# ============================================================
# Task 3 — Exception Handling
# ============================================================

print("\n===== TASK 3 =====")

# -------- Safe Divide --------
# this function safely divides two numbers
def safe_divide(a, b):

    try:
        result = a / b
        return result

    except ZeroDivisionError:
        return "Error: Cannot divide by zero"

    except TypeError:
        return "Error: Invalid input types"


# testing function
print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide("ten", 2))


# -------- Safe File Reader --------
# this function reads file safely without crashing
def read_file_safe(filename):

    try:
        file = open(filename, "r", encoding="utf-8")
        data = file.read()
        file.close()
        return data

    except FileNotFoundError:
        print("Error: File '" + filename + "' not found.")

    finally:
        # this will always execute
        print("File operation attempt complete.")


print(read_file_safe("python_notes.txt"))
read_file_safe("ghost_file.txt")


# -------- Input Loop --------
# this loop will keep running until user types 'quit'
# we also validate input before making API call
# we keep asking user again and again until valid input is given or user exits
while True:

    user_input = input("Enter product ID (1-100) or 'quit': ")

    if user_input == "quit":
        break

    # check if input is number
    if user_input.isdigit() == False:
        print("Invalid input")
        continue

    pid = int(user_input)

    # check valid range
    if pid < 1 or pid > 100:
        print("Out of range")
        continue

    try:
        url = "https://dummyjson.com/products/" + str(pid)

        response = requests.get(url, timeout=5)

        # here we check response status code manually
        # 404 means product not found, 200 means success
        if response.status_code == 404:
            print("Product not found.")
            log_error("lookup_product", "HTTPError", "404 Not Found for ID " + str(pid))

        elif response.status_code == 200:
            data = response.json()
            print(data["title"], "-", data["price"])

    except requests.exceptions.ConnectionError:
        print("Connection failed. Please check your internet.")
        log_error("lookup_product", "ConnectionError", "No internet")

    except requests.exceptions.Timeout:
        print("Request timed out. Try again later.")
        log_error("lookup_product", "Timeout", "Slow response")

    except Exception as e:
        log_error("lookup_product", "Exception", str(e))


# ============================================================
# Task 4 — Logging to File
# ============================================================

print("\n===== TASK 4 =====")

# force a connection error using invalid URL
try:
    requests.get("https://this-host-does-not-exist-xyz.com/api", timeout=5)

except Exception as e:
    log_error("forced_error", "ConnectionError", str(e))

# force HTTP error by using invalid product ID
try:
    res = requests.get("https://dummyjson.com/products/999", timeout=5)

    if res.status_code != 200:
        log_error("forced_error", "HTTPError", "404 Not Found for product ID 999")

except Exception as e:
    log_error("forced_error", "Exception", str(e))

# -------- Show Logs --------
# read and display log file content
try:
    file = open("error_log.txt", "r", encoding="utf-8")
    print("\n===== ERROR LOG =====")
    print(file.read())
    file.close()

except:
    print("No logs found.")