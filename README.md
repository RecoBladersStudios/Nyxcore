# NYXCORE N27

**NYXCORE** is the AI application. **CRYSTAL C27** is its separate intelligence engine.

This repository contains the first general-assistant application foundation: a browser chat UI, FastAPI backend, conversation memory, a safe calculator, and adapters for local or hosted language models.

> Important: the repository does not contain a newly trained foundation model. General-purpose language intelligence comes from the model you configure. CRYSTAL manages prompts, conversation context, and tools around that model.

## Features

- Responsive browser chat interface.
- CRYSTAL C27 reasoning/orchestration layer.
- Local conversation history.
- Safe arithmetic tool.
- Ollama support for running a model locally.
- OpenAI-compatible API support for hosted or self-hosted models.
- Health and capability endpoints.
- Pytest tests and GitHub Actions workflow.

## 1. Requirements

- Python 3.10 or newer.
- For local AI: install Ollama and download a model supported by your machine.
- Or use an OpenAI-compatible model service and its API credentials.

## 2. Install NYXCORE

Windows PowerShell:

    py -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    Copy-Item .env.example .env

macOS/Linux:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    cp .env.example .env

## 3. Configure a general AI model

### Option A — Ollama (local)

1. Install Ollama from https://ollama.com.
2. Start the Ollama application/server.
3. Download a model that your computer can run. For example:

       ollama pull llama3.2

4. Keep these settings in .env:

       NYXCORE_PROVIDER=ollama
       NYXCORE_MODEL_BASE_URL=http://127.0.0.1:11434
       NYXCORE_MODEL_NAME=llama3.2

Local models need disk space and memory. Choose a smaller model if your computer cannot run the example model.

### Option B — OpenAI-compatible API

Set the provider's actual base URL, model identifier, and API key in .env:

    NYXCORE_PROVIDER=openai-compatible
    NYXCORE_MODEL_BASE_URL=https://YOUR_PROVIDER_BASE_URL
    NYXCORE_MODEL_NAME=YOUR_MODEL_ID
    NYXCORE_MODEL_API_KEY=YOUR_SECRET_KEY

The adapter appends /chat/completions. Follow your provider's documentation for the correct base URL. Never put a real key in source code, GitHub, screenshots, or messages.

## 4. Run

    python -m uvicorn nyxcore.main:app --reload

Open http://127.0.0.1:8000

API docs: http://127.0.0.1:8000/docs

## 5. Tests

    pytest -q

## Project structure

- nyxcore/ — application, API, interface, settings, and memory.
- crystal/ — CRYSTAL engine, model adapters, reasoning, and calculations.
- tests/ — automated tests.

## Current limitations

NYXCORE does not yet have built-in live web search, image understanding, voice, autonomous actions, or its own trained foundation model. The capability endpoint reports current tool availability. These can be developed as separate, permission-controlled modules.

## Security

Run locally while developing. Never commit .env or expose API keys. Before public deployment, add authentication, rate limits, HTTPS, per-user data isolation, secure database storage, monitoring, and abuse protections. Local JSON memory is for development, not a multi-user production deployment.
