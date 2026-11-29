import os
from datetime import date, datetime
from functools import wraps

from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "change-this-secret-before-deployment")
database_url = os.environ.get("DATABASE_URL", "sqlite:///expenses.db")
if database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql://", 1)
app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    transactions = db.relationship("Transaction", backref="user", lazy=True, cascade="all, delete-orphan")

class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    kind = db.Column(db.String(10), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    transaction_date = db.Column(db.Date, nullable=False, default=date.today)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)

with app.app_context():
    db.create_all()

def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in to continue.", "warning")
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped

@app.route("/")
def home():
    return redirect(url_for("dashboard" if "user_id" in session else "login"))

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not name or not email or len(password) < 6:
            flash("Enter your name, a valid email, and a password with at least 6 characters.", "danger")
            return render_template("register.html")
        if User.query.filter_by(email=email).first():
            flash("An account with this email already exists.", "danger")
            return render_template("register.html")
        user = User(name=name, email=email, password_hash=generate_password_hash(password))
        db.session.add(user)
        db.session.commit()
        session["user_id"], session["user_name"] = user.id, user.name
        flash("Account created successfully!", "success")
        return redirect(url_for("dashboard"))
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password_hash, password):
            session.clear()
            session["user_id"], session["user_name"] = user.id, user.name
            return redirect(url_for("dashboard"))
        flash("Invalid email or password.", "danger")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("login"))

@app.route("/dashboard")
@login_required
def dashboard():
    items = Transaction.query.filter_by(user_id=session["user_id"]).order_by(Transaction.transaction_date.desc(), Transaction.id.desc()).all()
    income = sum(t.amount for t in items if t.kind == "income")
    expenses = sum(t.amount for t in items if t.kind == "expense")
    totals = {}
    for t in items:
        if t.kind == "expense":
            totals[t.category] = totals.get(t.category, 0) + t.amount
    return render_template("dashboard.html", items=items[:8], income=income, expenses=expenses,
                           balance=income-expenses, chart_labels=list(totals), chart_values=list(totals.values()))

@app.route("/transactions")
@login_required
def transactions():
    items = Transaction.query.filter_by(user_id=session["user_id"]).order_by(Transaction.transaction_date.desc(), Transaction.id.desc()).all()
    return render_template("transactions.html", items=items)

@app.route("/add", methods=["GET", "POST"])
@login_required
def add_transaction():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        category = request.form.get("category", "").strip()
        kind = request.form.get("kind", "")
        try:
            amount = float(request.form.get("amount", "0"))
            transaction_date = datetime.strptime(request.form.get("transaction_date", ""), "%Y-%m-%d").date()
        except (ValueError, TypeError):
            flash("Enter a valid amount and date.", "danger")
            return render_template("add_transaction.html")
        if not title or not category or kind not in ("income", "expense") or amount <= 0:
            flash("Please complete all fields. Amount must be greater than zero.", "danger")
            return render_template("add_transaction.html")
        db.session.add(Transaction(title=title, amount=amount, kind=kind, category=category,
                                    transaction_date=transaction_date, user_id=session["user_id"]))
        db.session.commit()
        flash("Transaction added.", "success")
        return redirect(url_for("transactions"))
    return render_template("add_transaction.html")

@app.route("/edit/<int:transaction_id>", methods=["GET", "POST"])
@login_required
def edit_transaction(transaction_id):
    item = Transaction.query.filter_by(id=transaction_id, user_id=session["user_id"]).first_or_404()
    if request.method == "POST":
        try:
            amount = float(request.form.get("amount", "0"))
            transaction_date = datetime.strptime(request.form.get("transaction_date", ""), "%Y-%m-%d").date()
        except (ValueError, TypeError):
            flash("Enter a valid amount and date.", "danger")
            return render_template("edit_transaction.html", item=item)
        title, category, kind = request.form.get("title", "").strip(), request.form.get("category", "").strip(), request.form.get("kind", "")
        if not title or not category or kind not in ("income", "expense") or amount <= 0:
            flash("Please complete all fields correctly.", "danger")
            return render_template("edit_transaction.html", item=item)
        item.title, item.amount, item.kind = title, amount, kind
        item.category, item.transaction_date = category, transaction_date
        db.session.commit()
        flash("Transaction updated.", "success")
        return redirect(url_for("transactions"))
    return render_template("edit_transaction.html", item=item)

@app.route("/delete/<int:transaction_id>", methods=["POST"])
@login_required
def delete_transaction(transaction_id):
    item = Transaction.query.filter_by(id=transaction_id, user_id=session["user_id"]).first_or_404()
    db.session.delete(item)
    db.session.commit()
    flash("Transaction deleted.", "info")
    return redirect(url_for("transactions"))

if __name__ == "__main__":
    app.run(debug=True)
