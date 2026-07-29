import sqlite3

conn = sqlite3.connect("gym.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS members (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT NOT NULL,

    email TEXT NOT NULL,

    phone TEXT NOT NULL,

    age INTEGER NOT NULL,

    gender TEXT NOT NULL,

    goal TEXT NOT NULL,

    plan TEXT NOT NULL,

    address TEXT NOT NULL,

    joining_date TEXT NOT NULL

)
""")

conn.commit()
conn.close()

print("✅ Database created successfully!")