#Exercise 1
import pandas as pd


df = pd.read_csv("data/messy_sales.csv")
print(df.info())
print(df.isnull().sum())


#Data quality issues observed:
#1. Column names have spaces and uppercase letters instead of snake_case.
#2. order_date is object dtype instead of datetime and contains mixed formats or missing/invalid entries.
#3. unit_price is object dtype (likely with '$' or ',' or missing values) instead of float, and quantity_sold may contain missing or extreme values.


# Exercise 2: Standardize column names to lowercase with underscores and print the list.
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_", regex=False)
print(df.columns.tolist())


# Exercise 3: Parse order_date as datetime and clean unit_price into a numeric column.
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df["unit_price"] = (
   df["unit_price"]
   .astype(str)
   .str.replace("$", "", regex=False)
   .str.replace(",", "", regex=False)
   .str.strip()
)
df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
print(df[["order_date", "unit_price"]].dtypes)
print(df[["order_date", "unit_price"]].isnull().sum())


# Exercise 4: Convert quantity_sold to numeric, drop incomplete rows, and inspect remaining data.
df["quantity_sold"] = (
   df["quantity_sold"]
   .astype(str)
   .str.replace(",", "", regex=False)
   .str.strip()
)
df["quantity_sold"] = pd.to_numeric(df["quantity_sold"], errors="coerce")
df_clean = df.dropna(subset=["order_date", "unit_price", "quantity_sold"]).copy()
print("Remaining rows:", len(df_clean))
print(df_clean.head())


# Exercise 5: Compute line_total, drop duplicate rows, and review summary metrics.
df_clean["line_total"] = df_clean["unit_price"] * df_clean["quantity_sold"]
df_clean = df_clean.drop_duplicates().copy()
print("Final cleaned rows:", len(df_clean))
print(df_clean[["line_total"]].describe())


# Exercise 6: Export the cleaned DataFrame to data/clean_sales.csv and confirm output.
df_clean.to_csv("data/clean_sales.csv", index=False)
print("Saved cleaned data to data/clean_sales.csv")


# Exercise 7: Reload data/clean_sales.csv and verify shape, columns, and missing values.
df_verified = pd.read_csv("data/clean_sales.csv")
print("Verified shape:", df_verified.shape)
print("Verified columns:", df_verified.columns.tolist())
print("Remaining nulls:", df_verified.isnull().sum().to_dict())
