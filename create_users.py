import sqlite3

conn = sqlite3.connect("database.db")
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT,
    role TEXT
)
""")

# default admin user
c.execute("""
INSERT INTO users (username, password, role)
VALUES ('admin', 'admin123', 'admin')
""")

conn.commit()
conn.close()

print("Users table created")
