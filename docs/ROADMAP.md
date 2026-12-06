# Six-month learning roadmap

Proposed schedule: December 2026–June 2027. Progress is evidence-based, not calendar-based. Each lesson introduces one concept, one exercise, expected results, debugging notes and a small Git commit. All future items below are planned, not implemented.

| Month | Focus | Deliverable |
| --- | --- | --- |
| 1 | Python, HTTP, Docker, pytest, test case schemas, deterministic batch execution | Local functional test runner |
| 2 | Threat modeling, OWASP categories, security regression, authorized local ZAP assessment, remediation/retest | Reproducible security evidence |
| 3 | Performance baselines, controlled Locust experiments, metrics, queue scheduling, comparison of runs | Bounded local performance runner |
| 4 | Claude structured output, MCP, approval gates, evidence-grounded triage | AI orchestration prototype |
| 5 | Telemetry, anomaly detection, RAG, evaluation against labeled incidents | Measured AI analysis quality |
| 6 | Dashboard, CI, packaging, security review, documentation and demo | Validated portfolio release |

## Design principles

- Test cases are versioned and repeatable; batch execution is separated from traffic generation.
- The scheduler accepts predefined lab workloads only. Independent enforcement of target scope, concurrency, duration and resource limits is required before execution.
- Load testing begins at a small baseline and stays inside an isolated environment with explicit approval and an emergency stop.
- Security findings carry evidence, confidence, remediation and retest status; an AI suggestion alone is not a confirmed vulnerability.
- The agent receives sanitized evidence and cannot run arbitrary commands or modify authorization.
- Record actual test counts, latency percentiles, error rate and run configuration. Do not invent benchmark results.
- Prefer one working component over several unfinished integrations.
