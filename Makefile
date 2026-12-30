
.PHONY: db-start db-migrate build run stop

# Start PostgreSQL
db-start:
	docker compose up -d db

# Build API and migration images
build:
	docker compose build api migrate

# Run database migrations
db-migrate:
	docker compose run --rm migrate

# Start everything in the correct order
run:
	docker compose up -d db
	docker compose build api migrate
	docker compose run --rm migrate
	docker compose up -d api

# Stop all services
stop:
	docker compose down

