import pandas as pd

# Read Walmart sales data
df = pd.read_csv("dataset/train.csv")

# Display the first 5 rows
print(df.head())

# Display dataset information
print(df.info())

# Display number of rows and columns
print("Dataset shape:", df.shape)

print("\nFirst 5 sales records: ")
print(df.head().to_string(index=False))

# Explore the other Walmart files

features = pd.read_csv("dataset/features.csv")
stores = pd.read_csv("dataset/stores.csv")
test = pd.read_csv("dataset/test.csv")

print("\n--- FEATURES ---")
print(features.head())
print(features.shape)
print(features.columns.tolist())

print("\n--- STORES ---")
print(stores.head())
print(stores.shape)
print(stores.columns.tolist())

print("\n--- TEST ---")
print(test.head())
print(test.shape)
print(test.columns.tolist())

# Check missing values

print("\n--- MISSING VALUES ---")

for name, data in [
   ("Train", df),
   ("Features", features),
   ("Stores", stores),
   ("Test", test)
]:
   print(f"\n{name}: ")
   print(data.isnull().sum())

# Check duplicate rows
print("\n--- DUPLICATE ROWS ---")

for name, data in[
   ("Train", df),
   ("Features", features),
   ("Stores", stores),
   ("Test", test)
]:
   print(name, ":", data.duplicated().sum())

print("\n--- MISSING DATA ANALYSIS ---")

print("CPI missing: ",
    features["CPI"].isnull().sum()
)

print("Unemployment missing: ",
    features["Unemployment"].isnull().sum()
)

print("Both missing: ",
    (features["CPI"].isnull() & features["Unemployment"].isnull()).sum()
)

print("\n--- SAMPLE MISSING ROWS ---")
print(features[
   features["CPI"].isnull()|features["Unemployment"].isnull()
   ].head(10).to_string(index=False)
)

# Investigate rows with missing economis=c data

missing_rows = features[
   features["CPI"].isnull()
]

print("\n--- MISSING DATA DETAILS ---")

print("Number of affected rows: ", len(missing_rows))

print("\nAffected stores: ")
print(sorted(missing_rows["Store"].unique()))

print("\nData range: ")
print(missing_rows["Date"].min())
print(missing_rows["Date"].max())

print("\nMissing rows by sotre: ")
print(missing_rows.groupby("Store").size())

print("\n--- MARKDOWN ANALYSIS ---")

markdown_columns = [
   "MarkDown1",
   "MarkDown2",
   "MarkDown3",
   "MarkDown4",
   "MarkDown5"
]

print(features[markdown_columns].describe())

print("\nMissing percentage: ")
print(
   features[markdown_columns].isnull().mean() * 100
)

print("\n--- MARKDOWN VALUE ANALYSIS ---")

for col in markdown_columns:
    print(f"\n{col}")
    print("Zero values: ", (features[col] == 0).sum())
    print("Negative values: ", (features[col] < 0).sum())
    print("Positive calues: ", (features[col] > 0).sum())

print("\n--- NEGATIVE MARKDOWN ROWS ---")

for col in markdown_columns:
    negative_rows = features[features[col] < 0]

    if not negative_rows.empty:
        print(f"\n{col}: ")
        print(negative_rows[["Store", "Date", col]].head(10))

print("\n--- MARKDOWN CLEANING CHECK ---")

for col in markdown_columns:
    negative_count = (features[col] < 0).sum()
    missing_count = features[col].isna().sum()
    total_count = len(features)

    print(f"\n{col}")
    print("Total rows: ", total_count)
    print("Negative value: ", negative_count)
    print("Missing values: ", missing_count)