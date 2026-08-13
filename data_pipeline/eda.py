import pandas as pd


# ============================================================
# 1. LOAD CLEAN DATA
# ============================================================

input_file = r"E:\Zepto_aiml_project\data_pipeline\books_clean.csv"

df = pd.read_csv(input_file)

print("Clean CSV loaded successfully!")
print("Number of rows:", len(df))
print("Number of columns:", len(df.columns))


# ============================================================
# 2. DISPLAY DATA
# ============================================================

print("\nFirst 5 rows")
print("==============================")
print(df.head())


# ============================================================
# 3. DATASET INFORMATION
# ============================================================

print("\nDataset Information")
print("==============================")
print(df.info())


# ============================================================
# 4. MISSING VALUES
# ============================================================

print("\nMissing Values")
print("==============================")
print(df.isnull().sum())


# ============================================================
# 5. BASIC STATISTICS
# ============================================================

print("\nBasic Statistics")
print("==============================")
print(df.describe())


# ============================================================
# 6. BOOKS BY CATEGORY
# ============================================================

print("\nBooks by Category")
print("==============================")
print(df["category"].value_counts())


# ============================================================
# 7. BOOKS BY RATING
# ============================================================

print("\nBooks by Rating")
print("==============================")
print(df["rating"].value_counts().sort_index())


# ============================================================
# 8. AVERAGE PRICE
# ============================================================

print("\nAverage Price")
print("==============================")

print("Average GBP Price:", round(df["price_gbp"].mean(), 2))
print("Average INR Price:", round(df["price_inr"].mean(), 2))


print("\n========================================")
print("EDA BASIC ANALYSIS COMPLETED")
print("========================================")