import sqlite3


# ============================================================
# 1. CONNECT TO DATABASE
# ============================================================

connection = sqlite3.connect(
    r"E:\Zepto_aiml_project\data_pipeline\books.db"
)

cursor = connection.cursor()


# ============================================================
# 2. BOOKS BY CATEGORY
# ============================================================

query1 = """
SELECT
    c.category_name,
    COUNT(b.book_id) AS total_books
FROM categories c
JOIN books b
    ON c.category_id = b.category_id
GROUP BY c.category_name;
"""

cursor.execute(query1)

results = cursor.fetchall()

print("\nBooks by Category")
print("==============================")

for row in results:
    print(
        "Category:",
        row[0],
        "| Total Books:",
        row[1]
    )


# ============================================================
# 3. AVERAGE PRICE BY CATEGORY
# ============================================================

query2 = """
SELECT
    c.category_name,
    ROUND(AVG(b.price_inr), 2) AS average_price_inr
FROM categories c
JOIN books b
    ON c.category_id = b.category_id
GROUP BY c.category_name;
"""

cursor.execute(query2)

results = cursor.fetchall()

print("\nAverage Price by Category")
print("==============================")

for row in results:
    print(
        "Category:",
        row[0],
        "| Average Price: Rs.",
        row[1]
    )


# ============================================================
# 4. TOP 10 MOST EXPENSIVE BOOKS
# ============================================================

query3 = """
SELECT
    title,
    ROUND(price_inr, 2) AS price_inr
FROM books
ORDER BY price_inr DESC
LIMIT 10;
"""

cursor.execute(query3)

results = cursor.fetchall()

print("\nTop 10 Most Expensive Books")
print("==============================")

for row in results:
    print(
        "Title:",
        row[0],
        "| Price: Rs.",
        row[1]
    )


# ============================================================
# 5. NUMBER OF BOOKS BY RATING
# ============================================================

query4 = """
SELECT
    rating,
    COUNT(*) AS total_books
FROM books
GROUP BY rating
ORDER BY rating;
"""

cursor.execute(query4)

results = cursor.fetchall()

print("\nNumber of Books by Rating")
print("==============================")

for row in results:
    print(
        "Rating:",
        row[0],
        "| Total Books:",
        row[1]
    )

# ============================================================
# 6. MOST EXPENSIVE BOOK IN EACH CATEGORY
# ============================================================

query5 = """
SELECT
    c.category_name,
    b.title,
    ROUND(b.price_inr, 2) AS price_inr
FROM books b
JOIN categories c
    ON b.category_id = c.category_id
WHERE b.price_inr = (
    SELECT MAX(b2.price_inr)
    FROM books b2
    WHERE b2.category_id = b.category_id
);
"""

cursor.execute(query5)

results = cursor.fetchall()

print("\nMost Expensive Book in Each Category")
print("==============================")

for row in results:
    print(
        "Category:",
        row[0],
        "| Title:",
        row[1],
        "| Price: Rs.",
        row[2]
    )

    # ============================================================
# 7. AVERAGE RATING BY CATEGORY
# ============================================================

query6 = """
SELECT
    c.category_name,
    ROUND(AVG(b.rating), 2) AS average_rating
FROM books b
JOIN categories c
    ON b.category_id = c.category_id
GROUP BY c.category_name
ORDER BY average_rating DESC;
"""

cursor.execute(query6)

results = cursor.fetchall()

print("\nAverage Rating by Category")
print("==============================")

for row in results:
    print(
        "Category:",
        row[0],
        "| Average Rating:",
        row[1]
    )

    # ============================================================
# 8. HIGHEST RATED BOOKS
# ============================================================

query7 = """
SELECT
    title,
    rating,
    ROUND(price_inr, 2) AS price_inr
FROM books
WHERE rating = 5
ORDER BY price_inr DESC;
"""

cursor.execute(query7)

results = cursor.fetchall()

print("\nHighest Rated Books")
print("==============================")

for row in results:
    print(
        "Title:",
        row[0],
        "| Rating:",
        row[1],
        "| Price: Rs.",
        row[2]
    )

    # ============================================================
# 9. BOOKS ABOVE AVERAGE PRICE
# ============================================================

query8 = """
SELECT
    title,
    ROUND(price_inr, 2) AS price_inr,
    rating
FROM books
WHERE price_inr > (
    SELECT AVG(price_inr)
    FROM books
)
ORDER BY price_inr DESC;
"""

cursor.execute(query8)

results = cursor.fetchall()

print("\nBooks Above Average Price")
print("==============================")

for row in results:
    print(
        "Title:",
        row[0],
        "| Price: Rs.",
        row[1],
        "| Rating:",
        row[2]
    )

    # ============================================================
# 10. CATEGORY WITH HIGHEST AVERAGE PRICE
# ============================================================

query9 = """
SELECT
    c.category_name,
    ROUND(AVG(b.price_inr), 2) AS average_price
FROM books b
JOIN categories c
    ON b.category_id = c.category_id
GROUP BY c.category_name
ORDER BY average_price DESC
LIMIT 1;
"""

cursor.execute(query9)

results = cursor.fetchall()

print("\nCategory with Highest Average Price")
print("==============================")

for row in results:
    print(
        "Category:",
        row[0],
        "| Average Price: Rs.",
        row[1]
    )
    
# ============================================================
# 6. CLOSE DATABASE
# ============================================================

connection.close()

print("\nDatabase connection closed.")