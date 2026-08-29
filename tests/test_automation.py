import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.dispatcher import registry

client = TestClient(app)

@pytest.fixture(autouse=True)
def clean_registry():
    registry.clear()

def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "healthy"

def test_event_ingestion_and_rule_matching():
    # Register subscriber
    client.post("/subscriptions", json={
        "subscription_id": "sub-101",
        "target_url": "https://api.chegg.com/webhooks/s3-events",
        "event_type": "aws.s3.object_created",
        "is_active": True
    })

    # Ingest event
    payload = {
        "event_id": "evt-9901",
        "source": "aws.s3.object_created",
        "tenant_id": "chegg-prod-01",
        "data": {"bucket": "student-qna-docs", "key": "question_1024.pdf"}
    }
    res = client.post("/events/ingest", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "PROCESSED"
    assert data["matched_rules"] == 2
    assert data["dispatched_webhooks"] == 1

def test_inactive_subscriber_ignored():
    client.post("/subscriptions", json={
        "subscription_id": "sub-102",
        "target_url": "https://api.chegg.com/webhooks/inactive",
        "event_type": "aws.s3.object_created",
        "is_active": False
    })

    payload = {
        "event_id": "evt-9902",
        "source": "aws.s3.object_created",
        "tenant_id": "external-tenant",
        "data": {}
    }
    res = client.post("/events/ingest", json=payload)
    assert res.status_code == 200
    assert res.json()["dispatched_webhooks"] == 0