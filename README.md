# Employee Management System (Python + MySQL CLI)

A menu-driven Python CLI application for managing employee records in MySQL using `PyMySQL` with parameterized SQL queries and input validation.

**Author:** Aditya Gupta

---

## Features

- **Add Employee:** Inserts a new employee record (`name`, `email`, `department`, `salary`) with duplicate-email handling (`IntegrityError`).
- **View Employees:** Queries and prints all records from the `employees` table.
- **Update Salary:** Updates an employee's salary by ID and checks `cursor.rowcount` for missing IDs.
- **Delete Employee:** Removes an employee record by ID with numeric validation.
- **Parameterized Queries:** Uses `%s` placeholders to guard against SQL injection.

---

## Project Structure

```text
employee-management-system/
├── employee_management.py  # Main Python CLI script
├── schema.sql              # MySQL database and table setup
├── requirements.txt        # Python dependency (PyMySQL)
├── README.md               # Project overview and usage instructions
└── .gitignore              # Standard Python ignore rules
```

---

## Setup & Usage

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Create the MySQL database and `employees` table:

   ```bash
   mysql -u root -p < schema.sql
   ```

3. Set your MySQL credentials as environment variables (optional defaults: `localhost`, `root`, `employee_db`):

   ```bash
   export MYSQL_HOST="localhost"
   export MYSQL_USER="root"
   export MYSQL_PASSWORD="your_mysql_password"
   export MYSQL_DATABASE="employee_db"
   ```

4. Run the CLI:

   ```bash
   python3 employee_management.py
   ```

---

## Author

**Aditya Gupta**  
GitHub: [@adityagupta8136-create](https://github.com/adityagupta8136-create)
