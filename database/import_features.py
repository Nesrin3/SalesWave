import csv
import pg8000
import os

connection = pg8000.connect(
   user=os.getenv("DB_USER"),
   password=os.getenv("DB_PASSWORD"),
   host=os.getenv("DB_HOST"),
   port=int(os.getenv("DB_PORT")),
   database=os.getenv("DB_NAME")
)

cursor = connection.cursor()

with open("dataset/features_cleaned.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        cursor.execute(
           """
           INSERT INTO features (
              store_id, date, temperature, fuel_price,
              markdown1, markdown2, markdown3, markdown4,markdown5,
              cpi, unemployment, is_holiday
           )
           VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
           ON CONFLICT (store_id, date) DO NOTHING
           """,
           (
              int(row["Store"]),
              row["Date"],
              float(row["Temperature"]),
              float(row["Fuel_Price"]),
              float(row["MarkDown1"]),
              float(row["MarkDown2"]),
              float(row["MarkDown3"]),
              float(row["MarkDown4"]),
              float(row["MarkDown5"]),
              float(row["CPI"]) if row["CPI"] else None,
              float(row["Unemployment"]) if row["Unemployment"] else None,
              row["IsHoliday"].lower() == "true"
           )
        )

connection.commit()

cursor.execute("SELECT COUNT(*) FROM features")
print("Number of feature records:", cursor.fetchone()[0])

cursor.close()
connection.close()