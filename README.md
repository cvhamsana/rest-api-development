# Student REST API

## Project Description

This project is a RESTful API developed using Flask and SQLite.

It supports CRUD operations with JWT Authentication, Input Validation, Error Handling, and API Documentation.

---

## Technologies Used

- Python
- Flask
- SQLite
- SQLAlchemy
- Flask JWT Extended
- Marshmallow
- Flasgger

---

## Features

- Create Student
- View All Students
- View Student by ID
- Update Student
- Delete Student
- JWT Authentication
- Input Validation
- Error Handling

---

## Installation

```bash
git clone <repository-url>

cd REST-API-Project

pip install -r requirements.txt

python app.py
```

---

## API Endpoints

| Method | Endpoint | Description |
|----------|-----------|-------------|
| POST | /login | Login |
| GET | /students | Get All Students |
| GET | /students/<id> | Get Student |
| POST | /students | Add Student |
| PUT | /students/<id> | Update Student |
| DELETE | /students/<id> | Delete Student |

---

## Author

Hamsana CV