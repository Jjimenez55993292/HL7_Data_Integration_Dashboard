from typing import Dict, List


def build_workflow_steps(event: Dict[str, object]) -> List[Dict[str, str]]:
    steps = [
        {"step": "Receive", "detail": f"Payload received from {event['source_system']}", "state": "done"},
        {"step": "Validate", "detail": f"Validated {event['message_standard']} structure and required fields", "state": "done"},
        {"step": "Transform", "detail": "Mapped source fields to canonical integration format", "state": "done"},
        {"step": "Persist", "detail": "Stored transaction record in SQL audit layer", "state": "done"},
        {"step": "Route", "detail": f"Routed message to {event['destination_system']}", "state": "done"},
        {"step": "Acknowledge", "detail": f"Engine status: {event['ack_status']}", "state": "review" if event['severity'] == 'review' else "done"},
    ]
    return steps
