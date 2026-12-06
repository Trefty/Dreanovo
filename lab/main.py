"""Synthetic API laboratory for SentinelAI. No production data."""
import os
from secrets import compare_digest
from typing import Annotated
from fastapi import FastAPI, Header, HTTPException, Response
from pydantic import BaseModel, Field, ConfigDict

app = FastAPI(title="SentinelAI Test Lab", version="0.1.0")
CATALOG = {1: {"id": 1, "name": "Demo service", "status": "active"},
           2: {"id": 2, "name": "Synthetic worker", "status": "active"}}

class ValidationInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=1, max_length=80)
    quantity: int = Field(strict=True, ge=1, le=100)

@app.middleware("http")
async def security_headers(request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Cache-Control"] = "no-store"
    return response

@app.get("/health")
def health():
    return {"status": "ok", "service": "sentinel-lab"}

@app.get("/api/items/{item_id}")
def get_item(item_id: int):
    if item_id not in CATALOG:
        raise HTTPException(404, "Item not found")
    return CATALOG[item_id]

@app.post("/api/validate")
def validate(payload: ValidationInput):
    return {"accepted": True, **payload.model_dump()}

@app.get("/api/protected")
def protected(x_lab_token: Annotated[str | None, Header()] = None):
    token = os.environ.get("LAB_TOKEN")
    if not token:
        raise HTTPException(503, "Lab token not configured")
    if not x_lab_token or not compare_digest(x_lab_token.encode(), token.encode()):
        raise HTTPException(401, "Unauthorized")
    return {"authorized": True, "data": "synthetic-only"}
