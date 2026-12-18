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

with open("dataset/stores_clean.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        cursor.execute(
           """
           INSERT INTO stores (store_id, store_type, size)
           VALUES (%s, %s, %s)
           ON CONFLICT (store_id) DO NOTHING
           """,
           (int(row["Store"]), row["Type"], int(row["Size"]))
        )

connection.commit()

cursor.execute("SELECT COUNT(*) FROM stores")
print("Number of stores:", cursor.fetchone()[0])

cursor.close()
connection.close()