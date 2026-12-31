import os
import pymysql


def get_connection():
    return pymysql.connect(
        host=os.getenv("MYSQL_HOST", "localhost"),
        user=os.getenv("MYSQL_USER", "root"),
        password=os.getenv("MYSQL_PASSWORD", ""),
        database=os.getenv("MYSQL_DATABASE", "employee_db"),
    )


def add_employee():
    name = input("Enter name: ")
    email = input("Enter email: ")
    department = input("Enter department: ")
    try:
        salary = float(input("Enter salary: "))
    except ValueError:
        print("❌ Invalid salary. Please enter a numeric value.")
        return

    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            """
            INSERT INTO employees (name, email, department, salary)
            VALUES (%s, %s, %s, %s)
            """,
            (name, email, department, salary),
        )
        conn.commit()
        print("✅ Employee added successfully!")
    except pymysql.err.IntegrityError:
        print("❌ Email already exists.")
    finally:
        conn.close()


def view_employees():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()
    conn.close()

    print("\n--- Employee List ---")
    if not employees:
        print("No employees found.")
    for e in employees:
        print(
            f"ID: {e[0]} | Name: {e[1]} | Email: {e[2]} | Dept: {e[3]} | Salary: {e[4]}"
        )


def update_salary():
    try:
        emp_id = int(input("Enter employee ID: "))
        new_salary = float(input("Enter new salary: "))
    except ValueError:
        print("❌ Invalid input. ID and salary must be numbers.")
        return

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE employees SET salary=%s WHERE id=%s", (new_salary, emp_id)
    )
    conn.commit()
    if cursor.rowcount == 0:
        print("❌ Employee not found.")
    else:
        print("✅ Salary updated successfully.")
    conn.close()


def delete_employee():
    try:
        emp_id = int(input("Enter employee ID to delete: "))
    except ValueError:
        print("❌ Invalid ID. Please enter a number.")
        return

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM employees WHERE id=%s", (emp_id,))
    conn.commit()
    if cursor.rowcount == 0:
        print("❌ Employee not found.")
    else:
        print("✅ Employee deleted successfully.")
    conn.close()


def main():
    while True:
        print("\n1. Add Employee")
        print("2. View Employees")
        print("3. Update Salary")
        print("4. Delete Employee")
        print("5. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            update_salary()
        elif choice == "4":
            delete_employee()
        elif choice == "5":
            print("👋 Exiting...")
            break
        else:
            print("❌ Invalid choice")


if __name__ == "__main__":
    main()
