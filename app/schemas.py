from typing import Dict, Any, Optional
from pydantic import BaseModel, Field
from datetime import datetime

class CloudEventPayload(BaseModel):
    event_id: str
    source: str = Field(..., example="aws.s3.object_created")
    tenant_id: str = Field(..., example="chegg-prod-01")
    data: Dict[str, Any]
    timestamp: Optional[str] = None

class WebhookSubscription(BaseModel):
    subscription_id: str
    target_url: str
    event_type: str
    is_active: bool = True

class WorkflowExecutionResponse(BaseModel):
    execution_id: str
    event_id: str
    status: str
    matched_rules: int
    dispatched_webhooks: int
    executed_at: str