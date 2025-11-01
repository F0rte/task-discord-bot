build:
	docker build -t task-discord-bot .

lint:
	uv run ruff check .

format:
	uv run ruff format .

typecheck:
	uv run ty check .

check: lint format typecheck