from typing import Dict, List
from app.schemas import WebhookSubscription

class WebhookRegistry:
    def __init__(self):
        self._subscriptions: Dict[str, List[WebhookSubscription]] = {}

    def register(self, sub: WebhookSubscription):
        if sub.event_type not in self._subscriptions:
            self._subscriptions[sub.event_type] = []
        self._subscriptions[sub.event_type].append(sub)

    def get_subscribers(self, event_type: str) -> List[WebhookSubscription]:
        return [s for s in self._subscriptions.get(event_type, []) if s.is_active]

    def clear(self):
        self._subscriptions.clear()

registry = WebhookRegistry()