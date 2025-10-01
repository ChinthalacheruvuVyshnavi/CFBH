import sqlite3

# Connect (creates file if it doesn’t exist)
conn = sqlite3.connect("feedback.db")
cursor = conn.cursor()

# Create feedback table
cursor.execute("""
CREATE TABLE IF NOT EXISTS feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    message TEXT NOT NULL
);
""")

conn.commit()
conn.close()
print("✅ Database and table created successfully!")
