import sqlite3

# Connect to database
conn = sqlite3.connect("feedback.db")
cursor = conn.cursor()

# Fetch all feedbacks
cursor.execute("SELECT * FROM feedback")
rows = cursor.fetchall()

for row in rows:
    print(f"ID: {row[0]}, Name: {row[1]}, Email: {row[2]}, Message: {row[3]}")

conn.close()
