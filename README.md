# SentinelAI

I am building an AI-driven test automation platform focused on penetration testing, bulk test execution and load testing.

## Architecture

Test inventory → Batch scheduler → Scope validation → Test runners → Evidence store → AI analysis

**Stack:** Python, FastAPI, pytest, Docker. Planned: OWASP ZAP, Locust, Claude, MCP, Prometheus and Grafana.

## Current progress

I implemented a local FastAPI lab, input validation, authentication checks, target allowlisting and 19 regression test cases. Runtime validation is pending.

## Run locally

```bash
sudo docker compose up --build -d
curl -fsS http://127.0.0.1:8000/health
sudo docker compose run --rm lab python -m pytest -q -p no:cacheprovider
```

[API documentation](http://127.0.0.1:8000/docs) · [Roadmap](docs/ROADMAP.md) · [Security](SECURITY.md)

I restrict testing to authorized, isolated environments.
