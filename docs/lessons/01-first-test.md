# Lesson 01 — First test

Goal: understand the difference between an application, a request, a response and a test.

The application is a synthetic FastAPI service inside Docker. The host calls its loopback-only port. The health endpoint returns a short JSON object.

## Exercise 1

```bash
cd ~/SentinelAI
git pull --ff-only
ls
```

Dockerfile describes how the image is built. compose.yaml describes the service. lab/main.py contains the API. tests/ contains assertions.

## Exercise 2

```bash
sudo docker compose up --build -d
sudo docker compose ps
```

Check that the lab container is running. If it is not, inspect logs:

```bash
sudo docker compose logs --tail=50 lab
```

## Exercise 3

```bash
curl -i http://127.0.0.1:8000/health
```

Expected: HTTP 200 and a JSON object containing status ok and service sentinel-lab. This is an expected result, not a recorded execution.

Explain in your own words: what is the request, what is the response, and what condition would make this test fail?

## Next lesson (after validation)

Write one assertion and then run the regression suite. No security scanner or load generator is required for this lesson.

Stop the lab when finished:

```bash
sudo docker compose down
```
