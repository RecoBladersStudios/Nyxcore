# NYXCORE N27 — Fandom & Beyond

**NYXCORE** is the browser-based AI application. **CRYSTAL C27** is its intelligence engine.

NYXCORE is designed for normal conversational questions, with extra focus on K-pop, Korean entertainment, Miraculous and Pokémon Horizons. It can search the public web for current information and pass the results to the connected language model.

## What it does
- Chat through a responsive website in Chrome or another browser.
- Understand ordinary language, follow-up questions and conversation history.
- Search the web for K-pop groups, idols, soloists, actors, releases, comebacks, tours, charts and entertainment news.
- Search for Miraculous characters, lore, episodes, seasons, films and official news.
- Search for Pokémon Horizons characters, Pokémon, episodes, arcs, seasons and official announcements.
- Answer general questions using the configured language model.
- Use a safe arithmetic calculator.

## Important architecture note
CRYSTAL is the application orchestration layer, not a newly trained foundation model. General language understanding comes from the model configured below. Live search uses the DDGS search library and requires an internet connection from the backend server. Search results are snippets and links; the AI should distinguish confirmed announcements from rumours.

## Run locally (Windows PowerShell)
1. Install Python 3.10+.
2. Create and activate an environment:
   ```powershell
   py -m venv .venv
   .venv\\Scripts\\Activate.ps1
   pip install -r requirements.txt
   Copy-Item .env.example .env
   ```
3. Install and run Ollama, then download a model suitable for your computer:
   ```powershell
   ollama pull llama3.2
   ```
4. Start NYXCORE:
   ```powershell
   python -m uvicorn nyxcore.main:app --host 127.0.0.1 --port 8000
   ```
5. Open **http://127.0.0.1:8000** in Chrome.

## Hosted model option
Set these values in your private `.env` file:
```env
NYXCORE_PROVIDER=openai-compatible
NYXCORE_MODEL_BASE_URL=https://YOUR_PROVIDER_BASE_URL
NYXCORE_MODEL_NAME=YOUR_MODEL_ID
NYXCORE_MODEL_API_KEY=YOUR_SECRET_KEY
```
The provider base URL must be compatible with the OpenAI Chat Completions API. Never commit real API keys to GitHub.

## Deploying it as a public website
This is a Python/FastAPI application, not a GitHub Pages-only static site. The website needs a Python-capable host to run the API and perform server-side web searches. Deploy the repository to a Python web host, set the environment variables there, and use this start command:
```bash
uvicorn nyxcore.main:app --host 0.0.0.0 --port $PORT
```
Do not expose the model API key in browser JavaScript. For public deployment, add authentication, rate limits, HTTPS, per-user data isolation and persistent database storage. A free host may sleep or have usage limits.

## API
- `GET /` — browser interface
- `GET /api/health` — application and model status
- `GET /api/capabilities` — available features
- `POST /api/chat` — chat with CRYSTAL
- `DELETE /api/conversations/{id}` — clear one conversation

## Tests
```bash
pytest -q
```

## Current limitations
- Search depends on the search provider and backend internet access; results may be incomplete or unavailable.
- The language model must be configured separately.
- Search is not a guarantee that every rumour, fan post, or breaking story is true.
- No image understanding, voice, autonomous actions, arbitrary file access or code execution yet.
- The GitHub repository page itself is source code; it does not run the app. Open the deployed app URL or the local server URL in Chrome.
