 

# 🚀 Full Stack Product Management App

A full-stack web application built using **FastAPI (Backend)** and **React.js (Frontend)** with **PostgreSQL database**.  
This project allows users to perform complete **CRUD operations** on products.

---

## 📌 Features

- 🔹 Add new products
- 🔹 View all products
- 🔹 Update product details
- 🔹 Delete products
- 🔹 Search & sort functionality (frontend)
- 🔹 REST API using FastAPI
- 🔹 PostgreSQL database integration
- 🔹 React UI with Axios API calls

---

## 🛠️ Tech Stack

### 🔹 Backend
- FastAPI
- SQLAlchemy
- PostgreSQL

### 🔹 Frontend
- React.js
- Axios
- CSS

---

## 📂 Project Structure

```

API_Project/
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│
├── main.py
├── models.py
├── database.py
├── database_model.py
├── .gitignore
└── README.md

````

---

## ⚙️ Setup Instructions

### 🔹 1. Clone the Repository

```bash
git clone https://github.com/Meghanagowd/API_Project.git
cd API_Project
````

---

## 🔹 2. Backend Setup (FastAPI)

### ✅ Create Virtual Environment

```bash
python -m venv fast_api_project
```

### ✅ Activate Environment

```bash
# Windows
fast_api_project\Scripts\activate
```

### ✅ Install Dependencies

```bash
pip install fastapi uvicorn sqlalchemy psycopg2
```

---

### 🔹 3. PostgreSQL Setup

* Install PostgreSQL
* Create database:

```sql
CREATE DATABASE telusko;
```

* Update database URL in `database.py`:

```python
db_url = "postgresql://postgres:your_password@localhost:5432/telusko"
```

---

### 🔹 4. Run Backend Server

```bash
uvicorn main:app --reload
```

Backend will run at:

```
http://127.0.0.1:8000
```

Swagger Docs:

```
http://127.0.0.1:8000/docs
```

---

## 🔹 5. Frontend Setup (React)

```bash
cd frontend
npm install
npm start
```

Frontend runs at:

```
http://localhost:3000
```

---

## 🔗 API Endpoints

| Method | Endpoint       | Description       |
| ------ | -------------- | ----------------- |
| GET    | /products/     | Get all products  |
| GET    | /products/{id} | Get product by ID |
| POST   | /products/     | Add new product   |
| PUT    | /products/{id} | Update product    |
| DELETE | /products/{id} | Delete product    |

---

## 🧠 Learning Highlights

* Integrated FastAPI with PostgreSQL using SQLAlchemy
* Built RESTful APIs
* Connected React frontend with backend using Axios
* Implemented CRUD operations end-to-end
* Handled CORS and API integration issues

---

## 📌 Future Improvements

* Authentication (JWT)
* Pagination & filtering (backend)
* Deployment (Render / Netlify)
* Validation improvements

---
## 💡 What I Learned

- How to build REST APIs using FastAPI  
- How to connect React frontend with backend using Axios  
- How to integrate PostgreSQL with SQLAlchemy  
- Debugging real-world issues like CORS, DB connection, and API errors  

 ## ⚠️ Challenges Faced

- Faced issues with PostgreSQL connection and database setup  
- Debugged API errors like 500 Internal Server Error  
- Learned how to properly structure backend and frontend integration  

````

---
 
  
