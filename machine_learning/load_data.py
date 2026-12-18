import pg8000
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import os

connection = pg8000.connect(
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

query = """
SELECT
   s.store_id,
   s.dept,
   s.date,
   s.weekly_sales,
   st.store_type,
   st.size,
   f.temperature,
   f.fuel_price,
   f.markdown1,
   f.markdown2,
   f.markdown3,
   f.markdown4,
   f.markdown5,
   f.cpi,
   f.unemployment,
   f.is_holiday
FROM sales s
JOIN stores st
   ON s.store_id = st.store_id
JOIN features f
   ON s.store_id = f.store_id
   AND s.date = f.date
"""

df = pd.read_sql(query, connection)

print("Data loaded successfully!")
print("Dataset shape: ", df.shape)




print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nData types:")
print(df.dtypes)

print("\nDuplicate rows:")
print(df.duplicated().sum())

df = pd.read_sql(query, connection)

df["date"] = pd.to_datetime(df["date"])

# Extract date features
df["year"] = df["date"].dt.year
df['month'] = df["date"].dt.month
df["week"] = df["date"].dt.isocalendar().week.astype(int)
df["day"] = df["date"].dt.day

print("\nNew date features:")
print(df[["date", "year", "month", "week", "day"]].head())

# Encode categorical features
df = pd.get_dummies(df, columns=["store_type"], dtype=int)

print("\nEncoded store type:")
print(df[["store_type_A","store_type_B", "store_type_C"]].head())

print("Date type:", df["date"].dtype)

print("\nAll columns:")
print(df.columns.tolist())

# Sort data by date
df = df.sort_values("date").reset_index(drop = True)

# Split data chronologically
split_date = df["date"].quantile(0.8)

train_df = df[df["date"] < split_date]
test_df = df[df["date"] >= split_date]

# Define features (x) and target (y)
X_train = train_df.drop(columns=["weekly_sales", "date"])


cpi_median = X_train["cpi"].median()
unemployment_median = X_train["unemployment"].median()

print("CPI median:", cpi_median)
print("Unemployment median:", unemployment_median)


Y_train = train_df["weekly_sales"]

X_test = test_df.drop(columns=["weekly_sales", "date"])
Y_test = test_df["weekly_sales"]

print("\nTraining data shape:", X_train.shape)
print("Testing data shape", X_test.shape)
print("Split date:", split_date)

print("\nTraining data types:")
print(X_train.dtypes)

print("\nNon-numeric columns:")
print(X_train.select_dtypes(exclude=["number", "bool"]).columns.tolist())

# Create the model
model = RandomForestRegressor(
    n_estimators=100,
    max_depth=20,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1
)

# Train the model
print("\nTraining the model...")
model.fit(X_train, Y_train)

print("Model trained successfully!")

# Make predictions
Y_pred = model.predict(X_test)
# Evaluate the model
mae = mean_absolute_error(Y_test, Y_pred)
rmse = np.sqrt(mean_squared_error(Y_test, Y_pred))
r2 = r2_score(Y_test, Y_pred)

print("\nModel Performance:")
print("MAE:", mae)
print("RMSE:", rmse)
print("R2 Score:", r2)

# Create models folder if it does not xist
os.makedirs("models", exist_ok=True)

# Save the trained model
joblib.dump(
   {"model": model,"feature_columns": X_train.columns.tolist()},
   "models/random_forest_model.pkl"
)

print("\nModel saved successfully!")


connection.close()