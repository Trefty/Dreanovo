# Dreanovo

**Intelligent Self-Evolving Test Framework**

I am building an AI-driven framework that generates, organizes and maintains regression test suites from API contracts, structured inputs and confirmed defects.

## Architecture

API contracts → Claude test planner → Schema and policy validation → Batch execution → Evidence store → Regression feedback

**Core:** Python, FastAPI, pytest, Docker.

**Planned:** Claude/MCP, contract change detection, semantic deduplication, authorized security testing, bounded load testing and evidence-based reports.

## Progress

I implemented a local API lab, input validation, authentication checks, target allowlisting and 19 regression test cases. Runtime validation is pending.

## Run locally

```bash
sudo docker compose up --build -d
curl -fsS http://127.0.0.1:8000/health
sudo docker compose run --rm lab python -m pytest -q -p no:cacheprovider
```

[Roadmap](docs/ROADMAP.md) · [Security](SECURITY.md)

I use synthetic data and authorized isolated environments. AI-generated test changes require validation and review; existing assertions are never silently weakened.
