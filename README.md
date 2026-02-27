# Cafe Management System

Simple Flask-based Cafe Management System (CRUD for Menu, Orders, Customers) suitable for a 3rd year project.

## Features
- Admin login (session-based)
- Menu management (add, view, edit, delete)
- Customer management (add, view, edit, delete)
- Order management (create, view, edit status, delete)
- MySQL database (via docker-compose)


## Run locally (without Docker)
Prerequisites: Python 3.8+, MySQL (or change `DATABASE_URL` in `cafe-management/config.py`)

1. Create & activate virtualenv:

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Configure database:
- Create a MySQL database named `cafe_db` and a user that matches the URI in `cafe-management/config.py`.

4. Run the app:

```bash
cd cafe-management
python app.py
```

Open http://localhost:5000

Default admin credentials: username `kullad_admin`, password `Nandini@704076#` (created on first run)


## Run with Docker (recommended)

Build and start services with docker-compose:

```bash
docker-compose up --build
```

This starts:
- MySQL database on port 3306
- Flask app on port 5001


## Notes
- The `cafe-management/config.py` picks DB connection from environment variable `DATABASE_URL`.
- Sample data: default admin is created automatically on first run.

## Project Structure
See the `cafe-management/` folder for app code, templates and static files.
