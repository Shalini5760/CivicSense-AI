from complaint_database import fetch_all


def show_dashboard():
    print("\n--- AUTHORITY DASHBOARD ---")
    for c in fetch_all():
        print("\nID:", c["complaint_id"])
        print("Category:", c["category"])
        print("Department:", c["department"])
        print("Priority:", c["priority"])
        print("Resolution:", c["resolution_time"])
def init_auth_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE,
            password TEXT,
            role TEXT
        )
    """)
    conn.commit()
    conn.close()
