# 🍬 Sweet Shop Management System

A full-stack Sweet Shop Management System built as part of an **AI Kata / Internship Assignment**. This project demonstrates clean architecture, backend authentication, and frontend integration using modern technologies.

---

## 🚀 Project Overview

The **Sweet Shop Management System** allows users to:

* Register and login securely using JWT authentication
* Manage sweet shop related data (extensible design)
* Interact with a FastAPI backend through a React frontend

The project focuses on **clean code, modular structure, and real-world backend–frontend interaction**.

---

## 🛠️ Tech Stack

### Backend

* **FastAPI** – High-performance Python web framework
* **JWT Authentication** – Secure login & registration
* **SQLAlchemy** – ORM
* **SQLite** – Database
* **Uvicorn** – ASGI server

### Frontend

* **React.js**
* **Axios** – API communication

### Tools

* **Python 3.13**
* **Node.js & npm**
* **Git & GitHub**

---

## 📁 Project Structure

```
sweet-shop-system/
│
├── sweet-shop-backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── models/
│   │   ├── routes/
│   │   ├── auth/
│   └── sweetshop.db
│
├── sweet-shop-frontend/
│   ├── src/
│   ├── package.json
│
├── .gitignore
├── README.md
```

---

## ⚙️ How to Run the Project

### 🔹 Backend Setup

```bash
cd sweet-shop-backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Backend will run at:

```
http://127.0.0.1:8000
```

Swagger API Docs:

```
http://127.0.0.1:8000/docs
```

---

### 🔹 Frontend Setup

```bash
cd sweet-shop-frontend
npm install
npm run dev
```

Frontend will run at:

```
http://localhost:5173
```

---

## 🔐 API Endpoints (Auth)

| Method | Endpoint           | Description       |
| ------ | ------------------ | ----------------- |
| POST   | /api/auth/register | User Registration |
| POST   | /api/auth/login    | User Login        |

---

## 🧪 Testing

* APIs tested using **Swagger UI**
* Login & Register verified with valid credentials

---

## 🤖 My AI Usage

AI tools were used **responsibly** during development:

* Understanding FastAPI architecture
* Debugging runtime and dependency errors
* Structuring JWT authentication logic
* Improving code readability and documentation

All business logic, integration, and debugging decisions were **understood and implemented manually**.

---

## 📌 Future Improvements

* Add role-based authorization
* Implement sweet inventory & order modules
* Add unit tests (TDD)
* Improve UI/UX

---

## 👤 Author

**Dnyaneswar Dhanaji Pawar**
GitHub: [https://github.com/maulipawar](https://github.com/maulipawar)

---

## ✅ Status

✔️ Backend completed
✔️ Frontend integrated
✔️ GitHub repository ready
✔️ Internship / AI Kata compliant

---

✨ *This project reflects practical full-stack development skills and clean coding practices.*
