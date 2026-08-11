import sqlite3

connection = sqlite3.connect("aerotrack.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS faults (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    aircraft TEXT NOT NULL,
    system TEXT NOT NULL,
    priority TEXT NOT NULL,
    description TEXT NOT NULL,
    status TEXT NOT NULL
)
""")

connection.commit()
connection.close()

print("Database created successfully!")