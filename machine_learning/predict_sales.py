import pg8000
import pandas as pd
import joblib
import os

# Connect to  PostgreSQL
connection = pg8000.connect(
   user=os.getenv("DB_USER"),
   password=os.getenv("DB_PASSWORD"),
   host=os.getenv("DB_HOST"),
   port=os.getenv("DB_PORT"),
   database=os.getenv("DB_NAME")
)

# Load test data from database
query = """
SELECT
   ts.store_id,
   ts.dept,
   ts.date,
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
   ts.is_holiday
FROM test_sales ts
JOIN stores st
   ON ts.store_id = st.store_id
JOIN features f
   ON ts.store_id = f.store_id
   AND ts.date = f.date
"""

df = pd.read_sql(query, connection)

connection.close()

print("Test data loaded successfully!")
print("Shape:", df.shape)
print(df.head())

# Fill missing values using training medians
df["cpi"] = df["cpi"].fillna(182.1628441)
df["unemployment"] = df["unemployment"].fillna(7.962)

print('\nMissing values after filling:')
print(df.isnull().sum())

print("\nMissing values:")
print(df.isnull().sum())

print("\nMissing values percentage:")
print((df.isnull().sum() / len(df) * 100).round(2))

# Convert data  into numerical features
df["date"] = pd.to_datetime(df["date"])

df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["week"] = df["date"].dt.isocalendar().week.astype(int)
df["day"] = df["date"].dt.day

# One_Hot encoding
df = pd.get_dummies(df, columns=["store_type"], dtype=int)

print("\nPrepared data shape:", df.shape)
print(df.head())

# Load saved model
saved_data = joblib.load("models/random_forest_model.pkl")

model = saved_data["model"]
feature_columns = saved_data["feature_columns"]

# Remove data column
X_predict = df.drop(columns=["date"])

# Match training features
X_predict = X_predict.reindex(
   columns=feature_columns,
   fill_value=0
)

print("\nPrediction data shape:", X_predict.shape)
print("\nFeature columns matched successfully!")

# Make sales predictions
predictions = model.predict(X_predict)

# Add predictions to dataframe
df["predicted_sales"] = predictions

print("\nPredictions completed successfully!")

print("\nFirst 10 predictions:")
print(df[["store_id", "dept", "date", "predicted_sales"]].head(10))

print("\nTotal predictions:", len(predictions))

# Connect to PostgreSQL again
connection = pg8000.connect(
   user=os.getenv("DB_USER"),
   password=os.getenv("DB_PASSWORD"),
   host=os.getenv("DB_HOST"),
   port=int(os.getenv("DB_PORT")),
   database=os.getenv("DB_NAME")
)

cursor = connection.cursor()

# Insert predictions into database
for _, row in df.iterrows():
    cursor.execute("""
       INSERT INTO prediction_results
       (store_id, dept, date, predicted_sales)
       VALUES (%s, %s, %s, %s)
       ON CONFLICT (store_id, dept, date)
       DO UPDATE SET predicted_sales = EXCLUDED.predicted_sales
    """,(
        int(row["store_id"]),
        int(row["dept"]),
        row["date"].date(),
        float(row["predicted_sales"])
    ))

connection.commit()

print("\nPredictions saved to database successfully!")

cursor.execute("SELECT COUNT(*) FROM prediction_results")
print("Saved predictions:", cursor.fetchone()[0])

cursor.close()
connection.close()
