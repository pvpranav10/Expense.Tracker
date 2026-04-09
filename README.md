# Expense Tracker

A personal expense tracker API built with FastAPI, SQLAlchemy, and JWT authentication.

## Features

- User registration and login with JWT
- Add, edit, view, and delete expenses
- Create and manage category tags for expenses

## Setup

1. Install Python 3.8+ from https://python.org
2. Install PostgreSQL and create a database named `expense_tracker`
3. Clone or download the project
4. Create a virtual environment: `python -m venv venv`
5. Activate it: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Linux/Mac)
6. Install dependencies: `pip install -r requirements.txt`
7. Update the database URL in `app/database.py` with your PostgreSQL credentials
8. Run the server: `uvicorn app.main:app --reload`
9. Access the API docs at http://127.0.0.1:8000/docs

## API Endpoints

- POST /auth/register - Register a new user
- POST /auth/login - Login and get JWT token
- GET /categories - List user's categories
- POST /categories - Create a category
- PUT /categories/{id} - Update a category
- DELETE /categories/{id} - Delete a category
- GET /expenses - List user's expenses
- POST /expenses - Create an expense
- PUT /expenses/{id} - Update an expense
- DELETE /expenses/{id} - Delete an expense

All expense and category endpoints require authentication via Bearer token.