from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
import os
import pg8000
from dotenv import load_dotenv

load_dotenv()

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from machine_learning.single_prediction import predict_single_sale

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "SalesWave Backend is running!"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    store_id = int(data.get("store_id"))
    department = int(data.get("department"))
    prediction_date = data.get("date")

    predicted_sales = predict_single_sale(
        store_id,
        department,
        prediction_date
    )

    if predicted_sales is None:
        return jsonify({
            "error": "No data found for this store and date"
        }), 404

    return jsonify({
        "predicted_sales": predicted_sales
    })

@app.route("/history", methods=["GET"])
def history():
    connection = pg8000.connect(
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        database=os.getenv("DB_NAME")
    )

    cursor = connection.cursor()

    cursor.execute("""
        SELECT history_id, store_id, dept, date, predicted_sales, created_at
        FROM prediction_history
        ORDER BY history_id DESC
        LIMIT 50
    """)

    rows = cursor.fetchall()

    history_data = []

    for row in rows:
        history_data.append({
            "history_id": row[0],
            "store_id": row[1],
            "department": row[2],
            "date": row[3].isoformat(),
            "predicted_sales": float(row[4]),
            "created_at": row[5].isoformat() if row[5] else None
        })

    cursor.close()
    connection.close()

    return jsonify(history_data)


@app.route("/stores", methods=["GET"])
def stores():
    connection = pg8000.connect(
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        database=os.getenv("DB_NAME")
    )

    cursor = connection.cursor()
    cursor.execute("""
    SELECT 
       s.store_id,
       s.store_type,
       s.size,
       COALESCE(AVG(p.predicted_sales), 0)::double precision
    FROM stores s
    LEFT JOIN prediction_results p
       ON s.store_id = p.store_id
    GROUP BY s.store_id, s.store_type, s.size
    ORDER BY s.store_id
    """)

    rows = cursor.fetchall()
    stores_data = []
    for row in rows:
        stores_data.append({
            "store_id": row[0],
            "type": row[1],
            "size": row[2],
            "average_sales": round(row[3], 2)
        })
    cursor.close()
    connection.close()

    return jsonify(stores_data)
if __name__ == "__main__":
    app.run(debug=True)