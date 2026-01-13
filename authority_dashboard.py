from complaint_database import fetch_all


def show_dashboard():
    print("\n--- AUTHORITY DASHBOARD ---")
    for c in fetch_all():
        print("\nID:", c["complaint_id"])
        print("Category:", c["category"])
        print("Department:", c["department"])
        print("Priority:", c["priority"])
        print("Resolution:", c["resolution_time"])
