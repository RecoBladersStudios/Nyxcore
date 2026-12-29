# NYXCORE N27
Powered by CRYSTAL C27 — first development release, 2027.

NYXCORE is the user-facing AI application. CRYSTAL is its separate intelligence engine.

## Included
- FastAPI web chat interface
- CRYSTAL C27 response engine
- Safe arithmetic calculator
- Local JSON conversation memory
- Optional OpenAI-compatible model API adapter
- Health endpoint and automated tests

The built-in demo mode is a lightweight local assistant, not a trained foundation model. Configure an AI provider for broader language-model responses.

## Run locally
Python 3.10+ recommended.

    python -m venv .venv
    .venv\\Scripts\\activate  (Windows)
    source .venv/bin/activate  (macOS/Linux)
    pip install -r requirements.txt
    python -m uvicorn nyxcore.main:app --reload

Open http://127.0.0.1:8000

## Optional model provider
Copy .env.example to .env and set NYXCORE_MODEL_BASE_URL, NYXCORE_MODEL_API_KEY, and NYXCORE_MODEL_NAME. Use an OpenAI-compatible chat-completions endpoint. Never commit .env or share your API key.

## Test
    pytest

## Structure
- nyxcore/: application, API, interface and memory
- crystal/: CRYSTAL engine, model adapter and calculations
- tests/: automated tests

Status: early development / beta. See SECURITY.md before public deployment.
