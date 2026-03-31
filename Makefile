PYTHON := uv run
SERVER := src.app.server.server:app
FRONTEND := src/app/frontend/app.py

.PHONY: install start-api start-ui start clean lint

install:
	uv sync

start-api: ## Run FastAPI Backend
	$(PYTHON) uvicorn $(SERVER) --reload --port 8000

start-ui: ## Run Streamlit Frontend
	$(PYTHON) streamlit run $(FRONTEND) --server.port 8501 --browser.gatherUsageStats false

start-app: ## Run both API and UI in parallel
	@echo "Starting API on port 8000 and UI on port 8501..."
	make -j2 start-api start-ui

opik-up: ## Start local Opik via Docker
	docker run -d -p 5173:5173 -p 8888:8888 --name opik-local ghcr.io/comet-ml/opik:latest || docker start opik-local

opik-down: ## Stop local Opik
	docker stop opik-local

lint: ## Run linting and formatting
	$(PYTHON) ruff check . --fix
	$(PYTHON) ruff format .

clean:
	rm -rf .venv
	find . -type d -name "__pycache__" -exec rm -rf {} +