
df = pd.read_csv("messy_sales.csv")

df.info()
print(df.isnull().sum())

# Data quality issues observed (computed from the loaded CSV):
missing = df.isnull().sum()
for column, count in missing[missing > 0].items():
    percent = count / len(df) * 100
    print(f"# {column} has {count} missing values ({percent:.1f}%).")

for column in df.select_dtypes(include="object").columns:
    values = df[column].dropna()
    numeric = pd.to_numeric(values, errors="coerce")
    if not values.empty and numeric.notna().all():
        print(f"# {column} is dtype object but contains numeric values; it may need a numeric dtype.")