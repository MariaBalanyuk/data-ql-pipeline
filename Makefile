.PHONY: install run test lint up down logs

install:
	pip install -r requirements.txt

run:
	python -m app.main

test:
	pytest

lint:
	ruff check app tests

up:
	docker compose up --build

down:
	docker compose down -v

logs:
	docker compose logs -f