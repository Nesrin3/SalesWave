import pandas as pd
import joblib
import pg8000
import os
from dotenv import load_dotenv

load_dotenv()

def predict_single_sale(store_id, department, prediction_date):

    #Connect to PostgreSQL
    connection = pg8000.connect(
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        database=os.getenv("DB_NAME")
    )

    # Load the trained model
    model_path = os.path.join(
        os.path.dirname(__file__),
        "..",
        "models",
        "random_forest_model.pkl"
    )

    model_data = joblib.load(model_path)

    model = model_data["model"]
    feature_columns = model_data["feature_columns"]

    cursor = connection.cursor()

    cursor.execute("""
      SELECT 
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
      FROM stores st
      JOIN features f ON st.store_id = f.store_id
      WHERE st.store_id = %s AND f.date = %s
""", (store_id, prediction_date))

    result = cursor.fetchone()

    if result is None:
        cursor.close()
        connection.close()
        return None

    columns = [desc[0] for desc in cursor.description]

    df = pd.DataFrame([result], columns=columns)

    df["store_id"] = store_id
    df["dept"] = department
    df["date"] = pd.to_datetime(prediction_date)

    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["week"] = df["date"].dt.isocalendar().week.astype(int)
    df["day"] = df["date"].dt.day

    df = pd.get_dummies(df, columns=["store_type"])

    df["cpi"] = df["cpi"].fillna(182.1628441)
    df["unemployment"] = df["unemployment"].fillna(7.962)

    df= df.drop(columns=["date"])
    df= df.reindex(columns=feature_columns, fill_value=0)

    prediction = float(model.predict(df)[0])

    cursor.execute("""
        INSERT INTO prediction_history
        (store_id, dept, date, predicted_sales)
        VALUES (%s, %s, %s, %s)
    """, (store_id, department, prediction_date, prediction))

    connection.commit()

    cursor.close()
    connection.close()

    return prediction

if __name__ == "__main__":
    result = predict_single_sale(20, 6, "2013-05-24")
    print("Predicted Sales:", result)