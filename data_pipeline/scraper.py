import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import csv


# ============================================================
# 1. WEBSITE
# ============================================================

BASE_URL = "https://books.toscrape.com/"


# ============================================================
# 2. DOWNLOAD MAIN WEBSITE
# ============================================================

response = requests.get(BASE_URL)

print("Main website status:", response.status_code)

if response.status_code != 200:
    raise Exception("Could not access Books to Scrape website")


# Convert HTML into BeautifulSoup
soup = BeautifulSoup(response.text, "html.parser")


# ============================================================
# 3. FIND ALL CATEGORIES
# ============================================================

category_list = soup.find("ul", class_="nav-list")

categories = category_list.find_all("a")

print("Total categories found:", len(categories))


# ============================================================
# 4. SELECT 3 ACTUAL BOOK CATEGORIES
# ============================================================

# The first link is the general "Books" link.
# We skip it and select the next 3 categories.

selected_categories = categories[1:4]


print("\nSelected categories:")

for category in selected_categories:
    print("-", category.text.strip())


# ============================================================
# 5. CREATE EMPTY LIST TO STORE BOOK DATA
# ============================================================

all_books = []


# ============================================================
# 6. SCRAPE EACH CATEGORY
# ============================================================

for category in selected_categories:

    category_name = category.text.strip()

    category_url = urljoin(
        BASE_URL,
        category["href"]
    )

    print("\n========================================")
    print("Category:", category_name)
    print("Category URL:", category_url)

    # Start with the first page
    current_url = category_url


    # ========================================================
    # 7. SCRAPE ALL PAGES OF THIS CATEGORY
    # ========================================================

    while current_url:

        print("Scraping:", current_url)

        category_response = requests.get(current_url)

        print(
            "Status:",
            category_response.status_code
        )

        if category_response.status_code != 200:
            print("Could not access:", current_url)
            break


        # Convert HTML to BeautifulSoup
        category_soup = BeautifulSoup(
            category_response.text,
            "html.parser"
        )


        # ====================================================
        # 8. FIND BOOKS ON CURRENT PAGE
        # ====================================================

        books = category_soup.find_all(
            "article",
            class_="product_pod"
        )

        print("Books on this page:", len(books))


        # ====================================================
        # 9. EXTRACT EACH BOOK
        # ====================================================

        for book in books:

            # Book title
            title = book.h3.a["title"]


            # Book price
            price = book.find(
                "p",
                class_="price_color"
            ).text.strip()


            # Star rating
            star_rating = book.find(
                "p",
                class_="star-rating"
            )["class"][1]


            # Availability
            availability = book.find(
                "p",
                class_="instock availability"
            ).text.strip()


            # Store the book
            all_books.append({
                "title": title,
                "price": price,
                "star_rating": star_rating,
                "availability": availability,
                "category": category_name
            })


        # ====================================================
        # 10. FIND NEXT PAGE
        # ====================================================

        next_button = category_soup.find(
            "li",
            class_="next"
        )


        if next_button:

            next_link = next_button.find("a")

            next_url = next_link["href"]

            current_url = urljoin(
                current_url,
                next_url
            )

        else:

            current_url = None


# ============================================================
# 11. PRINT TOTAL BOOKS
# ============================================================

print("\n========================================")

print(
    "Total books scraped:",
    len(all_books)
)


# ============================================================
# 12. CHECK MINIMUM 60 BOOKS
# ============================================================

if len(all_books) < 60:

    print(
        "WARNING: Less than 60 books were scraped."
    )

else:

    print(
        "SUCCESS: We have at least 60 books."
    )


# ============================================================
# 13. SAVE RAW DATA TO CSV
# ============================================================
# # ============================================================
# SAVE RAW DATA TO CSV
# ============================================================

output_file = r"E:\Zepto_aiml_project\data_pipeline\books_raw.csv"

with open(
    output_file,
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "title",
            "price",
            "star_rating",
            "availability",
            "category"
        ]
    )

    writer.writeheader()
    writer.writerows(all_books)

print("CSV FILE CREATED SUCCESSFULLY!")
print("Location:", output_file)
print("Number of rows:", len(all_books))

# ============================================================
# 14. DISPLAY FIRST 5 BOOKS
# ============================================================

print("\nFirst 5 books:")

for book in all_books[:5]:

    print("--------------------------------")

    print(
        "Title:",
        book["title"]
    )

    print(
        "Price:",
        book["price"]
    )

    print(
        "Star Rating:",
        book["star_rating"]
    )

    print(
        "Availability:",
        book["availability"]
    )

    print(
        "Category:",
        book["category"]
    )