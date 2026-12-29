# Security notes

Early development build. Keep the server on localhost while developing. Never commit API keys. Local conversation history is stored in data/conversations.json and should be treated as private. The calculator only accepts a small allowlist of arithmetic syntax; it does not execute Python statements.

Before public deployment, add authentication, rate limiting, HTTPS, database security, monitoring, and abuse controls.
