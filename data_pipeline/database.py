import sqlite3
import pandas as pd


# ============================================================
# 1. FILE PATHS
# ============================================================

input_file = r"E:\Zepto_aiml_project\data_pipeline\books_clean.csv"
database_file = r"E:\Zepto_aiml_project\data_pipeline\books.db"


# ============================================================
# 2. READ CLEAN CSV
# ============================================================

df = pd.read_csv(input_file)

print("Clean CSV loaded successfully!")
print("Number of books:", len(df))


# ============================================================
# 3. CONNECT TO SQLITE DATABASE
# ============================================================
import os

if os.path.exists(database_file):
    os.remove(database_file)
    print("Old database deleted.")
    
connection = sqlite3.connect(database_file)

cursor = connection.cursor()

print("SQLite database connected successfully!")


# ============================================================
# 4. CREATE CATEGORIES TABLE
# ============================================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS categories (
    category_id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_name TEXT UNIQUE NOT NULL
)
""")


# ============================================================
# 5. INSERT CATEGORIES
# ============================================================

categories = df["category"].drop_duplicates()

for category in categories:

    cursor.execute(
        """
        INSERT OR IGNORE INTO categories (category_name)
        VALUES (?)
        """,
        (category,)
    )


print("Categories inserted successfully!")


# ============================================================
# 6. CREATE BOOKS TABLE
# ============================================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    price_gbp REAL,
    price_inr REAL,
    rating INTEGER,
    in_stock BOOLEAN,
    category_id INTEGER,
    FOREIGN KEY (category_id)
        REFERENCES categories(category_id)
)
""")


# ============================================================
# 7. INSERT BOOKS
# ============================================================

for _, row in df.iterrows():

    # Find category_id
    cursor.execute(
        """
        SELECT category_id
        FROM categories
        WHERE category_name = ?
        """,
        (row["category"],)
    )

    category_id = cursor.fetchone()[0]


    # Insert book
    cursor.execute(
        """
        INSERT INTO books (
            title,
            price_gbp,
            price_inr,
            rating,
            in_stock,
            category_id
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            row["title"],
            row["price_gbp"],
            row["price_inr"],
            row["rating"],
            row["in_stock"],
            category_id
        )
    )


print("Books inserted successfully!")


# ============================================================
# 8. SAVE CHANGES
# ============================================================

connection.commit()

print("Changes committed successfully!")


# ============================================================
# 9. CHECK DATABASE
# ============================================================

cursor.execute("SELECT COUNT(*) FROM books")

book_count = cursor.fetchone()[0]

print("Books in database:", book_count)


cursor.execute("SELECT COUNT(*) FROM categories")

category_count = cursor.fetchone()[0]

print("Categories in database:", category_count)


# ============================================================
# 10. CLOSE DATABASE
# ============================================================

connection.close()

print("\n========================================")
print("DATABASE CREATION COMPLETED")
print("========================================")
print("Database saved to:", database_file)