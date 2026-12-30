# Student Management API

A RESTful student management API built with **FastAPI, PostgreSQL, SQLAlchemy, and Alembic**. The project is being developed as part of an SRE/DevOps learning journey, with the application as the starting point for future containerization, deployment, automation, and observability work.

## Current Features

- Create a student record.
- Retrieve all student records.
- Retrieve a student by ID.
- Update a student's details.
- Delete a student record.
- Validate request and response data with Pydantic.
- Persist student records in PostgreSQL through SQLAlchemy ORM.
- Keep database connection settings in an environment variable loaded from `.env`.
- Manage database schema changes with Alembic (migration setup is present; see the database migration note below).
- Log application events and errors.
- Check API and database availability through a health-check endpoint.
- Test API endpoints using Pytest and FastAPI's test client.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application language |
| FastAPI | REST API framework |
| PostgreSQL | Relational database |
| SQLAlchemy | ORM and database access |
| Pydantic | Request and response validation |
| Alembic | Database migration tooling |
| Uvicorn | ASGI development server |
| Pytest | Automated testing |
| SQLite | Isolated database used by the automated tests |


## Project Structure

```text
student-api/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI application and API endpoints
│   ├── database.py      # Database engine, session, and dependency
│   ├── models.py        # SQLAlchemy database models
│   └── schemas.py       # Pydantic request/response schemas
├── migrations/
│   ├── versions/        # Alembic migration scripts
│   ├── env.py
│   └── script.py.mako
├── tests/
│   ├── conftest.py      # Test database and client fixtures
│   └── test_students.py # API tests
├── .env                 # Local environment variables (not committed)
├── .gitignore
├── alembic.ini
└── requirements.txt
```

## Prerequisites

- Python 3.10 or a compatible newer Python version.
- PostgreSQL.
- Git.

## Local Development Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Hardik-sh-devops/student-management-api.git
   cd student-management-api
   ```

2. Create and activate a virtual environment:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

   On Windows PowerShell, activate it with:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a PostgreSQL database named `student_db` (or choose another name and use it in the connection string).

5. Create a `.env` file in the project root. Add your own PostgreSQL connection string; do not commit this file:

   ```env
   DATABASE_URL=postgresql://<username>:<password>@localhost:5432/student_db
   ```

6. Start the development server from the project root:

   ```bash
   uvicorn app.main:app --reload
   ```

7. Open the interactive API documentation:

   - Swagger UI: <http://127.0.0.1:8000/docs>
   - ReDoc: <http://127.0.0.1:8000/redoc>
   - Health check: <http://127.0.0.1:8000/healthcheck>

### Database migration note

Alembic has been initialized and migration autogeneration has been configured. The current initial migration was generated after the `students` table already existed in the development database, so that migration is empty. As a result, it does not yet create the table in a brand-new database. The initial migration needs to be made reproducible before `alembic upgrade head` can be documented as the complete fresh-database setup step.

## Running Tests

Run the test suite from the project root:

```bash
pytest -v
```

The tests use an isolated in-memory SQLite database through a FastAPI dependency override, rather than modifying the development PostgreSQL database. The current suite covers successful CRUD operations and not-found cases.

## Configuration and Security

- Set the database connection string through `DATABASE_URL` in your local `.env` file.
- `.env`, the virtual environment, and Python cache files are excluded through `.gitignore`.
- Never commit database passwords, API keys, access tokens, or other secrets.

## Project Status

**Completed so far:** FastAPI CRUD endpoints, PostgreSQL integration, SQLAlchemy models, Pydantic schemas, Alembic initialization, application logging, database health check, and automated API tests.

**Planned next:** Improve fresh-database migration setup, then extend the project with Docker, Kubernetes, CI/CD, infrastructure automation, monitoring, and logging/observability tooling.

---

This project is a work in progress and will evolve as additional SRE and DevOps practices are implemented.
