# Nopal Autonomous Game AI

Cloud-based strategy assistant for Magic Chess: Go Go. The initial release is a **decision-support prototype**: it accepts structured observations and returns strategy suggestions. It does not automate taps, swipes, purchases, or gameplay.

## Architecture

```
POCO M3 (manual screenshot / observation)
          |
          | HTTPS or private Tailscale network
          v
     FastAPI service (VPS)
          |
          v
  Strategy engine -> JSON advice
```

The first milestone deliberately avoids unattended gameplay automation, game-client modification, anti-cheat evasion, and credential collection.

## Requirements

- Python 3.11+
- Ubuntu VPS (or local Termux Python environment)
- Tailscale installed on the VPS and phone if you want private network access

## Run locally / on Ubuntu

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python -c "import secrets; print(secrets.token_hex(32))"
```

Put the generated value in `.env` as `API_TOKEN`, then:

```bash
set -a; . ./.env; set +a
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

For access from another Tailscale device, bind to the VPS Tailscale interface IP rather than exposing the service publicly:

```bash
uvicorn app.main:app --host YOUR_VPS_TAILSCALE_IP --port 8000
```

Restrict access with Tailscale ACLs and the VPS firewall. Never commit `.env` or share your API token.

## API

- `GET /health` — health check
- `POST /v1/analyze` — submit a structured game observation

Example:

```bash
curl http://127.0.0.1:8000/health
```

Interactive API documentation is available at `/docs` while the service is running.

## Current limitations

- No automatic screenshot capture or OCR yet.
- Hero names and synergy counts must be supplied as structured data.
- The strategy is a transparent baseline, not a guaranteed winning strategy.
- No game input or unattended gameplay control is implemented.

## Roadmap

1. Cloud API and authentication
2. Observation schema and baseline strategy
3. Screenshot annotation / manual review workflow
4. Optional OCR experimentation on user-provided screenshots
5. Strategy evaluation against documented game rules

Use the assistant in accordance with the game's terms and applicable rules.
