# SentinelAI

**Agentic Test Automation | Security Testing | Performance Engineering**

Independent six-month portfolio project (December 2026–June 2027). SentinelAI is intended to automate repeatable batches of functional and security tests, run controlled load experiments against an isolated laboratory, and use AI to plan, triage and explain evidence.

## Current milestone: 01 — Learn the foundation

Implemented: synthetic FastAPI endpoints, input validation, optional token authentication, baseline response headers, exact-target allowlist, isolated Docker Compose network and a regression suite. The 19 expected test cases have not yet been validated on the owner's Linux environment.

No penetration scan, load-testing engine, AI agent or MCP integration is implemented yet.

## Start here

Follow [Lesson 01](docs/lessons/01-first-test.md). Read [the six-month roadmap](docs/ROADMAP.md) and [security boundaries](SECURITY.md).

```bash
sudo docker compose up --build -d
sudo docker compose ps
curl -fsS http://127.0.0.1:8000/health
sudo docker compose run --rm lab python -m pytest -q -p no:cacheprovider
```

Open http://127.0.0.1:8000/docs for local API documentation. The optional protected endpoint returns 503 until LAB_TOKEN is configured locally. Stop with `sudo docker compose down`.

## Intended workflow

Test inventory → batch scheduler → scope and approval checks → isolated execution → structured evidence → AI analysis → regression report.

Security testing is the primary focus; bulk execution means repeatable batches of test cases, not unrestricted traffic. Load experiments will use explicit local targets, bounded concurrency and duration, resource budgets and stop conditions. AI cannot override these controls.

No employer code, credentials or production data.
