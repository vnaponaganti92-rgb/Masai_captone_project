import pandas as pd
import matplotlib.pyplot as plt


# ============================================================
# 1. LOAD CLEAN DATA
# ============================================================

input_file = "books_clean.csv"

df = pd.read_csv(input_file)

print("Clean CSV loaded successfully!")
print("Number of rows:", len(df))
print("Number of columns:", len(df.columns))


# ============================================================
# 2. BOOKS BY CATEGORY
# ============================================================

category_counts = df["category"].value_counts()

plt.figure(figsize=(8, 5))

category_counts.plot(kind="bar")

plt.title("Number of Books by Category")
plt.xlabel("Category")
plt.ylabel("Number of Books")

plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("books_by_category.png")

plt.close()


# ============================================================
# 3. BOOKS BY RATING
# ============================================================

rating_counts = df["rating"].value_counts().sort_index()

plt.figure(figsize=(8, 5))

rating_counts.plot(kind="bar")

plt.title("Number of Books by Rating")
plt.xlabel("Rating")
plt.ylabel("Number of Books")

plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("books_by_rating.png")

plt.close()


# ============================================================
# 4. PRICE DISTRIBUTION
# ============================================================

plt.figure(figsize=(8, 5))

plt.hist(df["price_inr"], bins=10)

plt.title("Book Price Distribution")
plt.xlabel("Price (INR)")
plt.ylabel("Number of Books")

plt.tight_layout()

plt.savefig("price_distribution.png")

plt.close()


# ============================================================
# 5. PRICE BY CATEGORY
# ============================================================

plt.figure(figsize=(8, 5))

df.boxplot(
    column="price_inr",
    by="category"
)

plt.title("Price Distribution by Category")
plt.suptitle("")

plt.xlabel("Category")
plt.ylabel("Price (INR)")

plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("price_by_category.png")

plt.close()


# ============================================================
# 6. COMPLETED
# ============================================================

print("\n========================================")
print("VISUALIZATION COMPLETED")
print("========================================")

print("Charts created:")
print("1. books_by_category.png")
print("2. books_by_rating.png")
print("3. price_distribution.png")
print("4. price_by_category.png")