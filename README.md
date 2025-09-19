
EAOS v1.1 — Ephemeral AI OS Starter

Goal: Plan → Dry-run → Approve → Execute → Verify → Heal, with no-OAuth-first connectors.

Quickstart

Start Ollama:

ollama serve
ollama pull mistral


Backend:

cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install --with-deps
export OLLAMA_URL=http://localhost:11434
export OLLAMA_MODEL=mistral
uvicorn app.main:app --reload --port 8000


Frontend:

cd ../frontend
npm i
npm run dev


Then open the app → run Setup Wizard tests → write a goal → Plan → Dry-run → Go Live.
