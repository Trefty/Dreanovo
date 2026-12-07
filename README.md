# SentinelAI

**AI-driven distributed systems validation platform**

I am building an independent platform for automated system validation, security assessment and performance engineering, extending my background in Linux, distributed systems, integration and test automation into applied AI engineering.

## Architecture

Test inventory → Policy gateway → Job scheduler → Isolated test runners → Evidence store → AI diagnostics

- Execution: Python, FastAPI, pytest, Docker; planned Kubernetes workers.
- Validation: bulk regression, authorized penetration testing and bounded load experiments.
- Observability: planned metrics, logs, traces and performance baselines.
- Intelligence: planned Claude/MCP integration, evidence-grounded triage, anomaly detection and evaluation.

## Progress

I implemented a local FastAPI lab, input validation, authentication checks, target allowlisting and 19 regression test cases. Runtime validation is pending. Distributed execution, security scanning, load testing and AI integration are planned.

## Local execution

```bash
sudo docker compose up --build -d
curl -fsS http://127.0.0.1:8000/health
sudo docker compose run --rm lab python -m pytest -q -p no:cacheprovider
```

[Roadmap](docs/ROADMAP.md) · [Security](SECURITY.md)

I use synthetic data and authorized isolated environments only. This is an independent project, not an employer system.
