# 🚀 Corporate Employee Management System

A Full-Stack Web Application to manage company departments and employees. This project demonstrates the integration of a **Python (Flask)** backend with a **MySQL** relational database.

![Dashboard Screenshot](https://via.placeholder.com/800x400?text=Your+Dashboard+Screenshot+Here)
*(Tip: Replace this link with an actual screenshot of your project later!)*

## 🛠️ Tech Stack
* **Backend:** Python 3, Flask
* **Database:** MySQL (Relational Data, Foreign Keys, Joins)
* **Frontend:** HTML5, CSS3, Jinja2 Templating
* **Tools:** VS Code, Postman, MySQL Workbench, Git

---

## ✨ Key Features
* **View All Employees:** Fetches data using SQL `LEFT JOIN` to display Department Names instead of just IDs.
* **Add Employee:** Dynamic form that pulls current departments from the database into a dropdown menu.
* **Delete Employee:** Removes records instantly from the database.
* **Data Integrity:** Implements **Cascading Deletes** (If a Department is deleted, linked employees are automatically removed).

---

## 📂 Project Structure
```text
Company-Dashboard-Python/
│
├── app.py                # The Flask Server (Backend Logic)
├── templates/            # HTML Files (Frontend UI)
│   └── index.html        # Main Dashboard
├── README.md             # Project Documentation
└── .gitignore            # Files to ignore (venv, etc.)
