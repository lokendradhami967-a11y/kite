# Kite — Flask Notes App

> A clean, beginner-friendly notes web app with user accounts, hashed passwords, and SQLite persistence.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?logo=sqlite&logoColor=white)

## Features

- User registration & login with Werkzeug password hashing
- `Flask-Login` session management with `@login_required` home route
- `User` and `Note` SQLAlchemy models with a one-to-many relationship
- Automatic `db.create_all()` on app startup
- Blueprint-based project structure and Bootstrap-styled templates

## Run Locally

```bash
git clone https://github.com/lokendradhami967-a11y/kite.git
cd kite
pip install flask flask-sqlalchemy flask-login werkzeug
python main.py
```

App runs on **http://127.0.0.1:5001**. The SQLite database is created at `instance/database.db`.

> Before deploying, replace `SECRET_KEY` in `website/__init__.py` with a strong random value from an environment variable.
