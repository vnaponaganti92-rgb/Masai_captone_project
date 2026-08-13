import pandas as pd


# ============================================================
# 1. READ RAW DATA
# ============================================================

input_file = "books_raw.csv"

df = pd.read_csv(input_file)

print("Raw data loaded successfully!")
print("Number of rows:", len(df))

print("\nRaw data:")
print(df.head())


# ============================================================
# 2. CLEAN PRICE
# ============================================================

df["price_gbp"] = (
    df["price"]
    .str.replace("Ã‚Â£", "", regex=False)
    .str.replace("Â£", "", regex=False)
    .str.replace("£", "", regex=False)
    .astype(float)
)

print("\nPrice cleaned successfully.")


# ============================================================
# 3. CONVERT STAR RATING
# ============================================================

rating_mapping = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

df["rating"] = df["star_rating"].map(rating_mapping)

print("\nRating converted successfully.")


# ============================================================
# 4. CONVERT AVAILABILITY
# ============================================================

df["in_stock"] = (
    df["availability"]
    .str.contains("In stock", case=False, na=False)
)

print("\nAvailability converted successfully.")


# ============================================================
# 5. GBP → INR
# ============================================================

GBP_TO_INR = 105.50

df["price_inr"] = df["price_gbp"] * GBP_TO_INR

print("\nCurrency conversion completed.")
print("Fixed conversion rate: 1 GBP = 105.50 INR")


# ============================================================
# 6. CHECK MISSING VALUES
# ============================================================

print("\nMissing values:")

print(
    df[
        [
            "title",
            "price_gbp",
            "rating",
            "in_stock",
            "price_inr",
            "category"
        ]
    ].isnull().sum()
)


# ============================================================
# 7. SELECT CLEAN COLUMNS
# ============================================================

clean_df = df[
    [
        "title",
        "price_gbp",
        "price_inr",
        "rating",
        "in_stock",
        "category"
    ]
]


# ============================================================
# 8. SAVE CLEAN DATA
# ============================================================

output_file = r"E:\Zepto_aiml_project\data_pipeline\books_clean.csv"

clean_df.to_csv(
    output_file,
    index=False
)

print("CLEAN CSV CREATED SUCCESSFULLY!")
print("Location:", output_file)
print("Number of rows:", len(clean_df))


print("\n========================================")
print("CLEANING COMPLETED")
print("========================================")

print("Clean data saved to:", output_file)
print("Number of books:", len(clean_df))

print("\nCleaned data:")
print(clean_df.head())