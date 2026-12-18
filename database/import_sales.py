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

with open("dataset/train_cleaned.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        cursor.execute(
           """
           INSERT INTO sales (
              store_id, dept, date, weekly_sales, is_holiday
           )
           VALUES (%s,%s,%s,%s,%s)
           ON CONFLICT (store_id, dept, date) DO NOTHING
           """,
           (
              int(row["Store"]),
              int(row["Dept"]),
              row["Date"],
              float(row["Weekly_Sales"]),
              row["IsHoliday"].lower() == "true"
           )
        )

connection.commit()

cursor.execute("SELECT COUNT(*) FROM sales")
print("Number of sales records: ", cursor.fetchone()[0])

cursor.close()
connection.close()