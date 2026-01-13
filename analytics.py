def get_analytics(complaints):
    priority_count = {}
    department_count = {}

    for c in complaints:
        # tuple access (NOT .get)
        category = c[2]
        department = c[3]
        priority = c[4]

        priority_count[priority] = priority_count.get(priority, 0) + 1
        department_count[department] = department_count.get(department, 0) + 1

    return priority_count, department_count
