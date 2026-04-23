# 🚀 SkillBridge Attendance Management API

A backend REST API built using **FastAPI** and **PostgreSQL** for managing attendance in a multi-role skilling programme.

This project implements authentication, role-based access control (RBAC), batch management, session tracking, and attendance monitoring.

---

# 📌 Features

* 🔐 JWT-based Authentication (Signup/Login)
* 👥 Role-Based Access Control (RBAC)
* 🏫 Batch & Session Management
* 📩 Batch Invite System (Token-based)
* 🧾 Attendance Marking System
* 👁️ Monitoring Officer Read-Only Access
* 🧪 Basic Pytest Test Coverage
* 🌱 Seed Script for Demo Data

---

# 🧑‍💻 User Roles

| Role               | Permissions                     |
| ------------------ | ------------------------------- |
| Student            | Join batch, mark attendance     |
| Trainer            | Create sessions, manage batches |
| Institution        | View batch summaries            |
| Programme Manager  | View overall summaries          |
| Monitoring Officer | Read-only access                |

---

# ⚙️ Tech Stack

* **Backend:** FastAPI
* **Database:** PostgreSQL
* **ORM:** SQLAlchemy
* **Authentication:** JWT (python-jose)
* **Password Hashing:** bcrypt (passlib)

---

# 📁 Project Structure

```
skillbridge/
│
├── src/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── auth.py
│   ├── dependencies.py
│   │
│   ├── routes/
│   │    ├── auth_routes.py
│   │    ├── batch_routes.py
│   │    ├── session_routes.py
│   │    ├── attendance_routes.py
│   │    ├── monitoring_routes.py
│
├── seed.py
├── requirements.txt
├── .env
└── README.md
```

---

# 🚀 Getting Started

## 1. Clone Repository

```
git clone <your-repo-url>
cd skillbridge
```

---

## 2. Create Virtual Environment

```
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

---

## 3. Install Dependencies

```
pip install -r requirements.txt
```

---

## 4. Setup Environment Variables

Create a `.env` file:

```
DATABASE_URL=postgresql://postgres:password@localhost:5432/skillbridge
SECRET_KEY=supersecret
ALGORITHM=HS256
API_KEY=monitor123
```

---

## 5. Run Server

```
uvicorn src.main:app --reload
```

API will be live at:

👉 http://127.0.0.1:8000
👉 Swagger Docs: http://127.0.0.1:8000/docs

---

# 🔐 Authentication

## Signup

```
POST /auth/signup
```

Request Body:

```
{
  "name": "John",
  "email": "john@mail.com",
  "password": "1234",
  "role": "student"
}
```

---

## Login

```
POST /auth/login
```

Response:

```
{
  "token": "<JWT_TOKEN>"
}
```

---

# 🔑 JWT Payload Structure

```
{
  "user_id": 1,
  "role": "student",
  "iat": <timestamp>,
  "exp": <timestamp>
}
```

---

# 📌 Core Endpoints

### 🏫 Batches

* `POST /batches/` → Create batch
* `POST /batches/{id}/invite` → Generate invite
* `POST /batches/join` → Join batch

---

### 📅 Sessions

* `POST /sessions/` → Create session

---

### 🧾 Attendance

* `POST /attendance/mark` → Mark attendance

---

### 👁️ Monitoring

* `GET /monitoring/attendance` → Read-only data
* `POST /monitoring/attendance` → ❌ Returns 405

---

# 🌱 Seed Data

Run:

```
python seed.py
```

Creates sample users:

| Role    | Email                           | Password |
| ------- | ------------------------------- | -------- |
| Trainer | [t@mail.com](mailto:t@mail.com) | 123      |
| Student | [s@mail.com](mailto:s@mail.com) | 123      |

---

# 🧪 Running Tests

```
pytest
```

---

# ⚠️ Error Handling

* 401 → Unauthorized (Invalid/Missing Token)
* 403 → Forbidden (Role not allowed)
* 404 → Resource not found
* 405 → Method not allowed
* 422 → Validation error

---

# 🔒 Security Notes

* Passwords are hashed using bcrypt
* JWT tokens expire after 24 hours
* Monitoring endpoints require restricted access
* API key used for monitoring token generation

---

# 🚧 Current Status

| Feature        | Status     |
| -------------- | ---------- |
| Authentication | ✅ Done     |
| RBAC           | ✅ Done     |
| Attendance     | ✅ Done     |
| Monitoring     | ✅ Done     |
| Tests          | ⚠️ Partial |
| Deployment     | ❌ Not done |

---

# 🔮 Future Improvements

* Token revocation (Redis blacklist)
* Refresh tokens
* Full test coverage
* Docker support
* CI/CD pipeline

---

# 📌 Notes

This project was developed as part of a **Python Developer Intern assignment**, focusing on backend system design, authentication, and role-based access control.

---
