import sqlite3


# Connect to database
connection = sqlite3.connect(
    r"E:\Zepto_aiml_project\data_pipeline\books.db"
)

cursor = connection.cursor()


# Check categories
print("\nCATEGORIES")
print("==============================")

cursor.execute("""
SELECT *
FROM categories
""")

categories = cursor.fetchall()

for category in categories:
    print(category)


# Check books
print("\nBOOKS")
print("==============================")

cursor.execute("""
SELECT *
FROM books
LIMIT 10
""")

books = cursor.fetchall()

for book in books:
    print(book)


# Check total books
cursor.execute("""
SELECT COUNT(*)
FROM books
""")

total_books = cursor.fetchone()[0]

print("\nTotal books:", total_books)


# Close connection
connection.close()