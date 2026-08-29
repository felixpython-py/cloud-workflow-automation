# Cloud Event-Driven Workflow Automation & Webhook Dispatcher Engine

A high-performance cloud event orchestration service built with Python, FastAPI, and Pydantic schema validation.

## Key Features
- Dynamic event routing for simulated AWS S3 / Cloud events.
- Multi-tenant rule-matching engine and active webhook subscriber registry.
- Automated test coverage via Pytest and Starlette TestClient.

## Run Locally
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
pytest