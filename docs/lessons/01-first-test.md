# 01 — API lab validation

I start with a local FastAPI service and verify its health endpoint.

```bash
cd ~/SentinelAI
git pull --ff-only
sudo docker compose up --build -d
curl -i http://127.0.0.1:8000/health
```

Expected: HTTP 200, status ok. Execution pending.
