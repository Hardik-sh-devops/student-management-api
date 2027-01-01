
.PHONY: db-start db-migrate docker-build run stop ci-setup build test lint

# Start PostgreSQL
db-start:
	docker compose up -d db

# Run database migrations
db-migrate:
	docker compose run --rm migrate

# Build Docker API and migration images
docker-build:
	docker compose build api migrate

# Start everything in the correct order
run:
	docker compose up -d db
	docker compose build api migrate
	docker compose run --rm migrate
	docker compose up -d api

# Stop all services
stop:
	docker compose down

# Install CI dependencies
ci-setup:
	python3 -m pip install --upgrade pip
	python3 -m pip install -r requirements-ci.txt

# Build/check Python application
build:
	python3 -m compileall -q app/

# Run automated tests
test:
	python3 -m pytest -v

# Perform Python code linting
lint:
	ruff check app/
