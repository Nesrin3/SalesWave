import pg8000
import csv
import os

connection = pg8000.connect(
   user=os.getenv("DB_USER"),
   password=os.getenv("DB_PASSWORD"),
   host=os.getenv("DB_HOST"),
   port=int(os.getenv("DB_PORT")),
   database=os.getenv("DB_NAME")
)

cursor = connection.cursor()

with open("dataset/test.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        cursor.execute("""
           INSERT INTO test_sales
           (store_id, dept, date, is_holiday)
           VALUES (%s, %s, %s, %s)
           ON CONFLICT (store_id, dept, date) DO NOTHING
        """,(
            int(row["Store"]),
            int(row["Dept"]),
            row["Date"],
            row["IsHoliday"].lower() == "true"
        ))

connection.commit()

cursor.execute("SELECT COUNT(*) FROM test_sales")
print("Number of test records:", cursor.fetchone()[0])

cursor.close()
connection.close()