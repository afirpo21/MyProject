from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# 1. DATABASE CONFIGURATION
def get_db_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='Funny123$',  # ⚠️ CHANGE THIS if needed
        database='CompanyDB'     # The DB we created earlier
    )

# 2. HOME ROUTE (View All Employees)
@app.route('/')
def index():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # We use a JOIN to show Department Name instead of just ID
    sql = """
        SELECT employees.emp_id, employees.name, employees.salary, departments.dept_name 
        FROM employees 
        LEFT JOIN departments ON employees.dept_id = departments.dept_id
    """
    cursor.execute(sql)
    employees = cursor.fetchall()
    
    # Get departments for the dropdown menu
    cursor.execute("SELECT * FROM departments")
    departments = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return render_template('index.html', employees=employees, departments=departments)

# 3. ADD EMPLOYEE ROUTE
@app.route('/add', methods=['POST'])
def add_employee():
    name = request.form['name']
    salary = request.form['salary']
    dept_id = request.form['dept_id']

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('INSERT INTO employees (name, salary, dept_id) VALUES (%s, %s, %s)', (name, salary, dept_id))
    conn.commit()
    conn.close()
    
    return redirect(url_for('index'))

# 4. DELETE EMPLOYEE ROUTE
@app.route('/delete/<int:id>')
def delete_employee(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM employees WHERE emp_id = %s', (id,))
    conn.commit()
    conn.close()
    
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)