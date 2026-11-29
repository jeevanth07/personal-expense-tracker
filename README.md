# Personal Expense Tracker

A full-stack expense tracking web application built with Python, Flask, SQLAlchemy, HTML, CSS, JavaScript and PostgreSQL.

## Features
- User registration and login
- Password hashing
- Add, view, edit and delete income/expense transactions
- Per-user transaction isolation
- Income, expense and balance summary
- Expense category chart
- Responsive dashboard

## Run locally
1. Create a virtual environment.
2. Install packages: `pip install -r requirements.txt`
3. Run: `python app.py`
4. Open `http://127.0.0.1:5000`

By default, the app uses SQLite locally so it can be tested without a database server. Set `DATABASE_URL` to a PostgreSQL connection string to use PostgreSQL.

## Render deployment
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`
- Add environment variables: `DATABASE_URL` and `SECRET_KEY`.

Use a free PostgreSQL provider such as Neon if its current free plan is available in your region. Free-tier limits and availability can change.
