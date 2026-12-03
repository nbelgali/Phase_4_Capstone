# FastAPI MySQLAlchemy Lab

This folder contains the NetPulse FastAPI and SQLAlchemy lab. SQLite is used by
default, so MySQL is not required for local development or tests.

## Run

From the repository root:

```bash
cd fastapi_mysqlAlchemy
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn fastapi_sqlalchemy_lab:app --host 127.0.0.1 --port 8000 --reload
```

Open http://127.0.0.1:8000/docs for the interactive API documentation.

## Test

With the virtual environment active, run:

```bash
pytest test_fastapi_sqlalchemy.py -v
```

To use MySQL instead of the default SQLite database, set `DATABASE_URL` before
starting Uvicorn. See the included `FastAPI_MySQL_SQLAlchemy_Cheatsheet_And_Lab-v2.docx`
for the MySQL setup commands.