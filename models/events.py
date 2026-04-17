from dataclasses import dataclass
from typing import Dict, List


@dataclass
class IntegrationEvent:
    event_time: str
    event_id: str
    patient_id: str
    patient_name: str
    room: str
    modality_key: str
    modality_label: str
    message_standard: str
    source_system: str
    destination_system: str
    status: str
    severity: str
    ack_status: str
    message_text: str
    summary: str
    metrics: Dict[str, str]
    destination_view: List[Dict[str, str]]
