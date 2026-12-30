# Student Management API

A RESTful Student Management API built with **FastAPI, PostgreSQL, SQLAlchemy, and Alembic**. This project is being developed as part of an SRE/DevOps learning journey, focusing on application development, database management, containerization, automation, and reliable local development workflows.

## Current Features

- Create a student record.
- Retrieve all student records.
- Retrieve a student by ID.
- Update a student's details.
- Delete a student record.
- Validate request and response data using Pydantic.
- Persist student records in PostgreSQL through SQLAlchemy ORM.
- Manage database schema changes using Alembic migrations.
- Configure database connections through environment variables.
- Log application events and errors.
- Check API and database availability through a health-check endpoint.
- Test API endpoints using Pytest and FastAPI's test client.
- Run the application and PostgreSQL using Docker Compose.
- Persist database data using Docker named volumes.
- Automate application setup using GNU Make.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application language |
| FastAPI | REST API framework |
| PostgreSQL | Relational database |
| SQLAlchemy | ORM and database access |
| Pydantic | Request and response validation |
| Alembic | Database schema migrations |
| Uvicorn | ASGI application server |
| Pytest | Automated testing |
| SQLite | Isolated database for automated tests |
| Docker | Application containerization |
| Docker Compose | Multi-container application management |
| GNU Make | Task automation |

## Project Structure

```text
student-api/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── schemas.py
├── migrations/
│   ├── versions/
│   ├── env.py
│   └── script.py.mako
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_students.py
├── .env
├── .dockerignore
├── .gitignore
├── alembic.ini
├── Dockerfile
├── docker-compose.yml
├── Makefile
├── requirements.txt
└── README.md
```

# Milestone 2: REST API and Database

## Application Development

Developed a RESTful API using FastAPI with the following CRUD operations:

| HTTP Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/students` | Create a student |
| GET | `/api/v1/students` | Retrieve all students |
| GET | `/api/v1/students/{student_id}` | Retrieve a student by ID |
| PUT | `/api/v1/students/{student_id}` | Update student details |
| DELETE | `/api/v1/students/{student_id}` | Delete a student |
| GET | `/healthcheck` | Check API and database health |

## Database Integration

- Integrated PostgreSQL as the application database.
- Used SQLAlchemy ORM to interact with database tables.
- Created a Student model containing ID, name, age, and email.
- Used Pydantic schemas for request and response validation.
- Configured database connections through environment variables.

## Database Migrations

- Initialized Alembic for database schema management.
- Configured Alembic to use SQLAlchemy metadata.
- Created an initial migration to generate the `students` table.
- Used `alembic upgrade head` to apply database migrations.

For a fresh database, run:

```bash
alembic upgrade head
```

## Logging and Health Checks

- Configured Python application logging.
- Added logs for important API operations and errors.
- Implemented a health-check endpoint that verifies database connectivity.

## Automated Testing

- Used Pytest for API testing.
- Used FastAPI dependency overrides for test database isolation.
- Used an in-memory SQLite database for automated tests.
- Covered CRUD operations and not-found scenarios.

Run tests:

```bash
pytest -v
```

# Milestone 3: Dockerization and One-Click Local Setup

## Dockerization

Containerized the FastAPI application using Docker.

Implemented:

- Multi-stage Dockerfile with separate builder and runtime stages.
- Python slim base image.
- Runtime environment variable configuration.
- Docker image versioning using semantic version tags.
- `.dockerignore` to exclude unnecessary files and secrets.
- Port exposure for the FastAPI application.

Build an image manually:

```bash
docker build -t student-api:0.1.1 .
```

## Docker Compose Setup

Implemented Docker Compose to manage the application and its dependent services.

The setup contains three services:

| Service | Responsibility |
|---|---|
| `db` | Runs PostgreSQL 14 |
| `migrate` | Runs Alembic database migrations |
| `api` | Runs the FastAPI application |

### Database Configuration

- PostgreSQL runs inside a Docker container.
- A named Docker volume (`postgres_data`) persists database records.
- A PostgreSQL health check verifies database readiness.
- The API and migration services connect to PostgreSQL through the Compose service hostname `db`.
- The database is mapped to host port `5432`.

### Migration Service

The migration service executes:

```bash
alembic upgrade head
```

It runs before the API starts, ensuring the database schema is prepared.

### Environment Configuration

Create a `.env` file in the project root:

```env
POSTGRES_PASSWORD=your_password
```

Docker Compose uses this variable to configure PostgreSQL and construct the API and migration database connection strings.

**Security:** Never commit `.env` or expose database credentials in public repositories.

## GNU Make and Automation

Created a Makefile to simplify application management.

### Available Make Commands

| Command | Description |
|---|---|
| `make db-start` | Starts the PostgreSQL container |
| `make db-migrate` | Executes Alembic database migrations |
| `make build` | Builds API and migration images |
| `make run` | Starts the database, runs migrations, and starts the API |
| `make stop` | Stops Docker Compose services |

### One-Command Application Startup

Run:

```bash
make run
```

The command performs the following operations:

1. Starts the PostgreSQL container.
2. Builds the API and migration images.
3. Waits for PostgreSQL to become healthy.
4. Runs database migrations.
5. Starts the FastAPI container.

Stop the application:

```bash
make stop
```

Stopping the services does not delete the persistent PostgreSQL volume.

## Access the Application

Once the containers are running:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc
- **Health Check:** http://localhost:8000/healthcheck

Check container status:

```bash
docker compose ps
```

Check application logs:

```bash
docker compose logs api
```

Check database logs:

```bash
docker compose logs db
```

## Prerequisites

For Docker-based development:

- Docker Engine or Docker Desktop.
- Docker Compose.
- GNU Make.
- Git.

For local Python development:

- Python 3.10 or a compatible newer version.
- PostgreSQL.

## Local Development Setup

Clone the repository:

```bash
git clone https://github.com/Hardik-sh-devops/student-management-api.git

cd student-management-api
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it on Linux/WSL:

```bash
source venv/bin/activate
```

On Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the database connection in `.env`:

```env
DATABASE_URL=postgresql://<username>:<password>@localhost:5432/student_db
```

For a fresh local database, apply migrations:

```bash
alembic upgrade head
```

Start the application:

```bash
uvicorn app.main:app --reload
```

## Configuration and Security

- Database connection details are managed through environment variables.
- `.env` is excluded through `.gitignore` and `.dockerignore`.
- Virtual environments and Python cache files are excluded from version control and Docker builds.
- Database credentials and other secrets should never be committed to GitHub.

---

This project is a work in progress and will evolve as additional SRE and DevOps practices are implemented.