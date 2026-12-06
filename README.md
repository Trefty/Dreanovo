# SentinelAI

Agentic Security & Performance Testing Framework — independent portfolio project.

## Phase 1 — Local API laboratory

Implemented: synthetic FastAPI endpoints, input validation, optional token authentication, baseline response headers, exact-target allowlist, isolated Docker Compose network and functional/security regression test suite. No AI integration, penetration scan or load testing yet.

## Run on Linux

```bash
sudo docker compose up --build -d
sudo docker compose ps
curl -fsS http://127.0.0.1:8000/health
sudo docker compose run --rm lab python -m pytest -q -p no:cacheprovider
```

Open http://127.0.0.1:8000/docs for the local API documentation. The optional protected endpoint returns 503 until LAB_TOKEN is configured locally. Stop with `sudo docker compose down`.

The test suite includes 19 collected cases (10 lab tests and 9 target-policy cases). Runtime execution is pending on the owner's Linux environment.

## Roadmap

1. Local lab and regression tests.
2. Authorized security assessment with OWASP ZAP in an isolated environment.
3. Bounded load tests and performance metrics.
4. Claude and MCP integration with deterministic authorization gates.
5. Anomaly detection and evidence-grounded analysis.
6. Dashboard and reproducible reports.

See [SECURITY.md](SECURITY.md). No employer code, credentials or production data.
