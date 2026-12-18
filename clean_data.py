import pandas as pd

# Read datasets
train = pd.read_csv("dataset/train.csv")
features = pd.read_csv("dataset/features.csv")
stores = pd.read_csv("dataset/stores.csv")

# Create copies
train_clean = train.copy()
features_clean = features.copy()
stores_clean = stores.copy()

print("Datasets loaded successfully")

print("Train shape: ", train_clean.shape)
print("Features shape: ", features_clean.shape)
print("Stores shape: ", stores_clean.shape)

# Convert Data columns to datetime
train_clean["Date"] = pd.to_datetime(train_clean["Date"])
features_clean["Date"] = pd.to_datetime(features_clean["Date"])

# Check date ranges
print("\n--- DATE RANGES ---")

print("Train: ")
print(train_clean["Date"].min())
print(train_clean["Date"].max())

print("\nFeatures: ")
print(features_clean["Date"].min())
print(features_clean["Date"].max())

# Check missing values in training period
train_dates = train_clean["Date"].unique()

features_train_period = features_clean[
   features_clean["Date"].isin(train_dates)
]

print("\n--- MISSING VALUES IN TRAINING PERIOD ---")
print(features_train_period.isnull().sum())

#--- MARKDOWN CLEANING ---

markdown_columns = [
   "MarkDown1",
   "MarkDown2",
   "MarkDown3",
   "MarkDown4",
   "MarkDown5"
]

# Replace missing values with 0
features[markdown_columns] = features[markdown_columns].fillna(0)

# Replace negative values with 0
for col in markdown_columns:
    features.loc[features[col] < 0, col] = 0

# Check the results
print("--- AFTER CLEANING ---")
print(features[markdown_columns].isnull().sum())
print("Negative values: ")
print((features[markdown_columns] < 0).sum())



# --- SAVE CLEANED DATASETS ---

features.to_csv("dataset/features_cleaned.csv", index=False)
train.to_csv("dataset/train_cleaned.csv", index=False)
stores.to_csv("dataset/stores_clean.csv", index=False)

print("All cleaned saved successfully!")