import sqlite3

def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS complaints (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            issue TEXT,
            category TEXT,
            department TEXT,
            priority TEXT,
            resolution_time TEXT
        )
    """)
    conn.commit()
    conn.close()

def save(data):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("""
        INSERT INTO complaints(issue, category, department, priority, resolution_time)
        VALUES (?, ?, ?, ?, ?)
    """, (
        data["issue"],
        data["category"],
        data["department"],
        data["priority"],
        data["resolution_time"]
    ))
    conn.commit()
    conn.close()

def fetch_all():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("SELECT * FROM complaints")
    rows = c.fetchall()
    conn.close()
    return rows
