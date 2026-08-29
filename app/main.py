from fastapi import FastAPI, HTTPException, status
from app.schemas import CloudEventPayload, WebhookSubscription, WorkflowExecutionResponse
from app.event_engine import CloudAutomationEngine
from app.dispatcher import registry

app = FastAPI(
    title="Cloud Workflow Automation & Event Dispatcher Engine",
    version="1.0.0",
    description="Event-driven automation microservice for processing cloud signals and routing asynchronous webhooks."
)

@app.get("/health", tags=["Monitoring"])
def health_check():
    return {"status": "healthy", "service": "cloud-workflow-automation"}

@app.post("/subscriptions", status_code=status.HTTP_201_CREATED, tags=["Webhooks"])
def create_subscription(sub: WebhookSubscription):
    registry.register(sub)
    return {"message": "Subscription registered successfully", "subscription": sub}

@app.post("/events/ingest", response_model=WorkflowExecutionResponse, status_code=status.HTTP_200_OK, tags=["Event Ingestion"])
def ingest_cloud_event(event: CloudEventPayload):
    if not event.event_id or not event.source:
        raise HTTPException(status_code=400, detail="Event ID and source are required.")
    return CloudAutomationEngine.process_event(event)