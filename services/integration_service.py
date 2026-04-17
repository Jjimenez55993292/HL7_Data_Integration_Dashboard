import random
from typing import Dict

from repository.db import IntegrationRepository
from services.message_builder import MessageBuilder
from services.simulator import DataSimulator


class IntegrationService:
    def __init__(self, repository: IntegrationRepository) -> None:
        self.repository = repository
        self.simulator = DataSimulator()
        self.message_builder = MessageBuilder()

    def process_event(self, patient: Dict[str, str], modality: Dict[str, str]) -> Dict[str, object]:
        payload = self.simulator.build_event_payload(patient=patient, modality=modality)
        message_text = self.message_builder.build_message(patient=patient, modality=modality, payload=payload)
        event = {
            "event_id": f"EVT-{random.randint(100000, 999999)}",
            "patient_id": patient["patient_id"],
            "patient_name": patient["patient_name"],
            "room": patient["room"],
            "modality_key": modality["key"],
            "modality_label": modality["label"],
            "message_standard": modality["message_standard"],
            "message_text": message_text,
            "ack_status": "AA - Application Accept" if payload["severity"] == "normal" else "AE - Accept with exception/review",
            **payload,
        }
        self.repository.insert_event(event)
        return event
