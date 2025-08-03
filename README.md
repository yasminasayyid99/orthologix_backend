Orthologix Backend API
This is the backend API for the Orthologix Surgical Outcomes Tracker, built with Flask and SQLite. It supports user registration, login, and logging of surgery outcomes for surgeons and admins.

Features
User registration with hashed password storage

User login with authentication

Logging surgeries (procedure type, outcome score, complications, etc.)

SQLite database powered by SQLAlchemy ORM

API Endpoints
1. POST /register
Registers a new user.

Request JSON:
{
"username": "drsmith",
"password": "secure123",
"role": "surgeon"
}

Response:
{
"message": "User registered successfully"
}

2. POST /login
Logs in an existing user.

Request JSON:
{
"username": "drsmith",
"password": "secure123"
}

Response:
{
"message": "Login successful",
"user_id": 1,
"role": "surgeon"
}

3. POST /log-surgery
Logs a new surgery outcome.

Request JSON:
{
"patient_id": "P12345",
"procedure_type": "Knee Replacement",
"date": "2025-08-03",
"outcome_score": 82.3,
"complication": "none",
"user_id": 1
}

Response:
{
"message": "Surgery logged successfully"
}

🛠Setup Instructions
Clone this repo:
git clone https://github.com/yasminasayyid99/orthologix_backend.git
cd orthologix_backend

(Optional) Create and activate a virtual environment:
python3 -m venv venv
source venv/bin/activate (or venv\Scripts\activate on Windows)

Install dependencies:
pip install -r requirements.txt

Run the app:
python app.py

Files
app.py — Flask application with all routes

models.py — Database models (User, Surgery)

requirements.txt — Python dependencies

README.md — Project overview and instructions

