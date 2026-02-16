# 🛒 Django E-Commerce Web Application

A full-featured E-Commerce web application built using Django.  
This system supports Customer and Vendor roles, product management, cart functionality, order processing, payment handling, search features, and an admin dashboard.

---

## 🚀 Features

- User Authentication (Customer & Vendor)
- Vendor Product Management
- Add to Cart & Checkout System
- Order Management
- Payment Module
- Product Search
- Admin Dashboard
- Customer & Vendor Profiles
- Feedback System

---

## 🛠️ Tech Stack

- Backend: Django (Python)
- Frontend: HTML, CSS, JavaScript
- Database: SQLite (Default)
- Version Control: Git & GitHub

---

## 📂 Project Structure

```
Ecommerce_360digrii/
│
├── cart/
├── contact/
├── data/
├── ecommerce/
├── home/
├── login/
├── order/
├── payment/
├── products/
├── search/
├── signup/
├── static/
├── templates/
├── manage.py
├── requirements.txt
└── README.md
```

---

# ⚙️ How To Run This Project On Your System

Follow these steps carefully.

---

## 1️⃣ Clone Repository

```bash
git clone https://github.com/ILLA-DHANA-RAJU/Ecommerce_360digrii.git
cd Ecommerce_360digrii
```

---

## 2️⃣ Create Virtual Environment

⚠️ This project does NOT include a `.venv` folder.  
Each user must create their own virtual environment.

### Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Mac/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## 3️⃣ Install Required Packages

Make sure `requirements.txt` exists.

If not, generate it:

```bash
pip freeze > requirements.txt
```

Then install dependencies:

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 5️⃣ Create Admin User (Optional)

```bash
python manage.py createsuperuser
```

---

## 6️⃣ Run Development Server

```bash
python manage.py runserver
```

Open in browser:

```
http://127.0.0.1:8000/
```

---

# 🔒 Important Notes

- Do NOT upload `.venv/`
- Do NOT upload `__pycache__/`
- Do NOT upload `.pyc` files
- Do NOT upload `db.sqlite3`
- Do NOT upload `media/` folder

Each developer must create their own environment and database.

---

# 📄 .gitignore (Required)

Create a file named `.gitignore` and add:

```
# Python
__pycache__/
*.pyc
*.pyo

# Virtual Environment
.venv/
env/

# Database
db.sqlite3

# Media Files
media/

# OS Files
.DS_Store
Thumbs.db
```

---

# 🧠 Learning Purpose

This project was developed as part of full stack training at 360digrii to understand real-world e-commerce architecture using Django.

---

# 👨‍💻 Author

Dhana Raju Illa  
Full Stack Developer  
360digrii Training Project

---

# 📜 License

This project is for educational and learning purposes only.
