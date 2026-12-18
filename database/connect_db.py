import pg8000
import os
from dotenv import load_dotenv

load_dotenv()

connection = pg8000.connect(
   user=os.getenv("DB_USER"),
   password=os.getenv("DB_PASSWORD"),
   host=os.getenv("DB_HOST"),
   port=int(os.getenv("DB_PORT")),
   database=os.getenv("DB_NAME")
)

cursor = connection.cursor()

cursor.execute("SELECT version()")

result = cursor.fetchone()

print("Connected successfully!")
print(result[0])

cursor.close()
connection.close()