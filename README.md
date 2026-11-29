# SpendWise – Personal Expense Tracker

A full-stack web application that helps users record income and expenses, review transaction history, and understand their spending through a simple financial dashboard.

## Live Demo

The application is deployed on Render.\n\n**Live application:** https://spendwise-expense-tracker-pvqa.onrender.com/login

## Features

- User registration and login
- Password hashing using Werkzeug security utilities
- Add, view, edit, and delete income and expense transactions
- User-specific transaction access
- Dashboard showing total income, total expenses, and current balance
- Expense breakdown by category using a doughnut chart
- Search transactions by their displayed details
- Responsive web interface

## Technology Stack

| Layer | Technologies |
| --- | --- |
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| Database access | Flask-SQLAlchemy (ORM) |
| Database | SQLite by default; PostgreSQL supported through `DATABASE_URL` |
| Chart | Chart.js |
| Deployment | Render |
| Version control | Git and GitHub |
| Production server | Gunicorn |

## How It Works

1. A user registers or logs in through the web interface.
2. Flask handles the incoming HTTP request and checks the user's session.
3. SQLAlchemy reads or writes the user's transaction records in the configured database.
4. The dashboard calculates income, expenses, balance, and category totals.
5. The frontend displays the returned information and the spending chart.

## Project Structure

```text
personal-expense-tracker/
├── app.py
├── requirements.txt
├── Procfile
├── render.yaml
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── transactions.html
│   ├── add_transaction.html
│   └── edit_transaction.html
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── main.js
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/jeevanth07/personal-expense-tracker.git
cd personal-expense-tracker
```

### 2. Create and activate a virtual environment

Windows:

```bash
python -m venv venv
venv\\Scripts\\activate
```

macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set a secret key

Set a unique `SECRET_KEY` environment variable before running the application. Do not commit real secrets to GitHub.

PowerShell:

```powershell
$env:SECRET_KEY = "replace-with-a-long-random-secret"
```

macOS / Linux:

```bash
export SECRET_KEY="replace-with-a-long-random-secret"
```

### 5. Start the application

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

By default, the application uses a local SQLite database. To use PostgreSQL, configure the `DATABASE_URL` environment variable with a PostgreSQL connection string.

## Deployment

The repository includes a `render.yaml` Blueprint configuration.

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`
- Set `SECRET_KEY` as a secure environment variable (the Blueprint can generate one).
- Set `DATABASE_URL` to a persistent PostgreSQL database if persistent cloud data is required.

**Note:** Render free web services have an ephemeral local filesystem. If the app uses its default SQLite database on that filesystem, database contents may not persist across restarts or redeployments. Configure a persistent external database before using the app for important data. Free hosting may also spin down when idle.

## Database Models

- **User:** stores a user's name, unique email address, and password hash.
- **Transaction:** stores a title, amount, type (income or expense), category, date, and the associated user ID.

## Future Improvements

- Add automated tests and database migrations
- Add stronger form protection and validation
- Add date-range and category filters
- Add export options for transaction reports
- Improve accessibility and add more dashboard insights

## Repository

Source code: https://github.com/jeevanth07/personal-expense-tracker

---

This project is intended as a learning and portfolio project. Avoid entering real or sensitive financial information into a demo deployment.
