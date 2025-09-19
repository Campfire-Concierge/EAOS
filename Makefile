.PHONY: help setup backend frontend start dev playwright clean

help:
	@echo "Targets:"
	@echo "  setup        - Create venv, install backend deps, Playwright browsers, npm deps"
	@echo "  backend      - Run FastAPI (uvicorn) on :8000"
	@echo "  frontend     - Run Vite dev server on :5173"
	@echo "  start/dev    - Run backend + frontend"
	@echo "  playwright   - Install Playwright browsers"
	@echo "  clean        - Remove backend venv"

setup:
	cd backend && python -m venv .venv && . .venv/bin/activate && pip install -U pip && pip install -r requirements.txt
	cd backend && . .venv/bin/activate && python -m playwright install --with-deps
	cd frontend && npm i

backend:
	cd backend && . .venv/bin/activate && OLLAMA_URL?=http://localhost:11434 OLLAMA_MODEL?=mistral uvicorn app.main:app --reload --port 8000

frontend:
	cd frontend && npm run dev

start: backend frontend
dev: start

playwright:
	cd backend && . .venv/bin/activate && python -m playwright install --with-deps

clean:
	rm -rf backend/.venv
