# EAOS Backend

## Prereqs
- Python 3.11+
- Ollama running (`ollama serve`), model `mistral`

## Setup
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install --with-deps
export OLLAMA_URL=http://localhost:11434
export OLLAMA_MODEL=mistral
uvicorn app.main:app --reload --port 8000

