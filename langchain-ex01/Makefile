.PHONY: setup install run clean lint check

PYTHON := poetry run python
APP    := main.py

## setup — initialize poetry project and install all deps
setup:
	poetry install --no-root

## install — lock and install (use after editing pyproject.toml)
install:
	poetry lock
	poetry install --no-root

## run — execute the main entry point
run:
	$(PYTHON) $(APP)

## clean — remove caches and build artifacts
clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name .mypy_cache -exec rm -rf {} + 2>/dev/null || true
	rm -rf .pytest_cache dist

## lint — run ruff if available
lint:
	poetry run ruff check .

## check — verify deps resolve correctly
check:
	poetry check
	poetry show --tree
