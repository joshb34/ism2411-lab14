#Filling missing values feels the most ambiguous because it could introduce inaccurate assumptions.
#My comments should explain the reason behind each decision.
# the answer needs to match the actual output.


import messy_sales.csv as pd

sales = pd.read_csv("data/messy_sales.csv")
sales.columns = sales.columns.str.lower().str.replace(" ", "_")
print(sales.columns.tolist())

sales.info()
print("\nMissing values per column:")
print(sales.isnull().sum())

shape_before = sales.shape
# Drop rows without essential order identifiers so those records cannot be reliably used.
sales = sales.dropna(subset=["order_id", "order_date"])
# Fill missing numeric values with their column means to retain otherwise usable rows.
numeric_columns = sales.select_dtypes(include="number").columns
sales[numeric_columns] = sales[numeric_columns].fillna(sales[numeric_columns].mean())

print(f"\nShape before cleaning: {shape_before}")
print(f"Shape after cleaning: {sales.shape}")
print("\nMissing values after cleaning:")
print(sales.isnull().sum())

sales["order_date"] = pd.to_datetime(sales["order_date"], errors="coerce")
print(f"\nDates converted to NaT: {sales['order_date'].isna().sum()}")
sales["unit_price"] = (
    sales["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)
sales["quantity_sold"] = sales["quantity_sold"].astype(int)
sales["revenue"] = (sales["unit_price"] * sales["quantity_sold"]).round(2)

print("\nUpdated dtypes:")
print(sales.dtypes)

duplicate_count = sales.duplicated().sum()
print(f"\nDuplicate rows: {duplicate_count}")
sales = sales.drop_duplicates()
print(f"Shape after removing duplicates: {sales.shape}")

print("\nSummary statistics before removing placeholder quantities:")
print(sales.describe())

# quantity_sold maxes at 9,999 while its median is 3; 9,999 is a data-entry placeholder,
# not a real order, and it inflates the mean, so remove those rows.
# Minimum revenue is negative; these are valid customer returns/refunds, so keep them.
# Maximum revenue is $59,994; this may represent a legitimate unusually large bulk order.
sales = sales.drop(sales[sales["quantity_sold"] == 9999].index)
print(f"\nShape after removing 9,999-quantity placeholders: {sales.shape}")

sales.to_csv("data/clean_sales.csv", index=False)

print("\nReloaded CSV without parsing dates:")
reloaded_sales = pd.read_csv("data/clean_sales.csv")
reloaded_sales.info()

# Use this same line to load the cleaned data in Lab 15.
sales = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print("\nReloaded CSV with order_date parsed:")
sales.info()
