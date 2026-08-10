# 🏥 MediCare Clinic Management System

A Healthcare Appointment Management System built using **FastAPI**, **SQLAlchemy**, **SQLite**, **Pydantic**, and **JWT Authentication**.

This project allows patients to register, login, book appointments with doctors, manage appointments, and provides role-based access control with secure authentication.

---

# 📌 Project Objective

The goal of this project is to provide a RESTful Healthcare API that enables:

* Patient Registration
* Patient Login using JWT Authentication
* Doctor Management
* Appointment Booking
* Appointment Cancellation
* Appointment Rescheduling
* Conflict Checking
* Working Hours Validation
* Role-Based Authorization
* Request & Response Validation

---

# 🚀 Technologies Used

* Python
* FastAPI
* SQLAlchemy ORM
* SQLite Database
* Pydantic
* JWT Authentication
* Passlib (bcrypt hashing)
* Pytest
* Uvicorn

---

# 📂 Project Structure

```text
FastAPIProject/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── auth.py
├── dependencies.py
│
├── routers/
│   ├── patient.py
│   ├── appointment.py
│   └── authentication.py
│
├── services/
│   └── appointment_service.py
│
├── tests/
│   ├── test_unit.py
│   └── test_api.py
│
├── healthcare.db
├── requirements.txt
└── README.md
```

---

# 📌 Features Implemented

## Patient Management

* Register Patient
* Get Patient Details
* Update Patient Information
* View Patient Profile

---

## Authentication

* Secure Password Hashing using bcrypt
* JWT Token Generation
* JWT Token Validation
* Protected Endpoints
* Role-Based Access Control

---

## Doctor Management

* Create Doctor
* View Doctors
* Doctor Specialization Support
* Working Hours Configuration

---

## Appointment Management

* Create Appointment
* View Appointments
* Cancel Appointment
* Reschedule Appointment
* Appointment Status Tracking

---

# 🔒 Security Features

### Password Hashing

Passwords are never stored in plain text.

```python
hashed_password = hash_password(password)
```

Passwords are stored as bcrypt hashes.

---

### JWT Authentication

After successful login:

```text
Patient Login
     ↓
JWT Token Generated
     ↓
Client Stores Token
     ↓
Protected Endpoints Access
```

---

### Authorization

Protected routes verify:

* Valid JWT Token
* Patient Identity
* User Role

---

# 🗄 Database Design

## Patient Table

Stores:

* Patient ID
* Full Name
* Date of Birth
* Gender
* Contact Number
* Email
* Allergies
* Password Hash
* Registration Date
* Status

---

## Doctor Table

Stores:

* Doctor ID
* Full Name
* Specialization
* Contact Number
* Working Start Time
* Working End Time
* Working Days
* Status

---

## Appointment Table

Stores:

* Appointment ID
* Patient ID
* Doctor ID
* Appointment Date
* Start Time
* End Time
* Reason
* Status

Relationships:

```text
Patient 1 ---- * Appointment

Doctor 1 ---- * Appointment
```

---

# 📌 API Validation

Validation is performed using Pydantic Schemas.

Examples:

```python
email: EmailStr
```

Invalid emails automatically return:

```text
422 Unprocessable Entity
```

Separate schemas are used for:

```text
Create
Update
Response
```

This improves security and maintainability.

---

# 📌 Business Rules Implemented

## Appointment Conflict Check

A doctor cannot have two appointments at the same time.

Example:

```text
10:00 - 11:00 Existing Appointment

10:30 - 11:30 New Appointment

Result:
Conflict Detected
```

---

## Working Hours Validation

Appointments must be booked only within doctor working hours.

Example:

```text
Working Hours:
09:00 AM - 05:00 PM

Appointment:
08:00 AM

Rejected
```

---

## Working Days Validation

Appointments are allowed only on doctor's configured working days.

Example:

```text
Working Days:
Monday-Friday

Appointment:
Saturday

Rejected
```

---

## Past Date Validation

Appointments cannot be booked in the past.

Example:

```text
Appointment:
01-Jan-2020

Rejected
```

---

# 🧪 Testing

The project includes both Unit Tests and API Tests using Pytest.

---

## Unit Tests

Location:

```text
tests/test_unit.py
```

Covered Scenarios:

✅ No conflict when slots don't overlap

✅ Conflict when slots overlap exactly

✅ Conflict when slots partially overlap

✅ No conflict for different doctors

✅ Within working hours accepted

✅ Outside working hours rejected

✅ Non-working day rejected

✅ Past datetime rejected

---

## API Tests

Location:

```text
tests/test_api.py
```

Covered Scenarios:

✅ Endpoint without token returns 401

✅ Invalid email rejected

✅ Missing required field rejected

✅ Duplicate patient registration rejected

✅ Booking in past rejected

✅ Booking outside working hours rejected

✅ Double booking rejected

✅ Cancel then rebook succeeds

✅ Reschedule conflict rejected

---

# ▶️ Running The Project

## Create Virtual Environment

```bash
python -m venv .venv
```

Activate:

```bash
.venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run FastAPI Server

```bash
uvicorn main:app --reload
```

Server:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

---

# ▶️ Running Tests

Run all tests:

```bash
pytest -v
```

Run Unit Tests:

```bash
pytest tests/test_unit.py -v
```

Run API Tests:

```bash
pytest tests/test_api.py -v
```

---

# 📌 Design Principles Followed

* Layered Architecture
* Separation of Concerns
* Database Layer (SQLAlchemy)
* Validation Layer (Pydantic)
* Authentication Layer (JWT)
* Service Layer (Business Logic)
* Router Layer (Endpoints)
* Unit Testing
* API Testing

---

# 🎯 Evaluation Requirements Covered

### Functional Requirements

* Patient Registration
* Authentication
* Appointment Booking
* Appointment Cancellation
* Appointment Rescheduling
* Conflict Detection
* Working Hours Validation

### Non-Functional Requirements

* Pydantic Validation
* JWT Security
* Error Handling
* OpenAPI Documentation
* Unit Testing
* API Testing
* Organized Project Structure

---

# 👨‍💻 Developed By

**Mariyam Seemab**

Healthcare Appointment Management System using FastAPI, SQLAlchemy, SQLite, JWT Authentication, and Pytest.
