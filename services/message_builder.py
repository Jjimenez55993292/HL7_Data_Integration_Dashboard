import json
import random
from datetime import datetime
from typing import Dict


class MessageBuilder:
    def build_message(self, patient: Dict[str, str], modality: Dict[str, str], payload: Dict[str, object]) -> str:
        builders = {
            "bedside_monitor": self._build_monitor_message,
            "lab_analyzer": self._build_lab_message,
            "radiology_order": self._build_radiology_message,
        }
        return builders[modality["key"]](patient, payload)

    def _build_monitor_message(self, patient: Dict[str, str], payload: Dict[str, object]) -> str:
        values = payload["clinical_values"]
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        msg_id = f"MSG{random.randint(10000, 99999)}"
        return (
            f"MSH|^~\\&|PHILIPS_MONITOR|ICU|INTEGRATION_ENGINE|HOSPITAL|{timestamp}||ORU^R01|{msg_id}|P|2.5\n"
            f"PID|1||{patient['patient_id']}^^^HOSPITAL^MR||{patient['patient_name'].upper().replace(' ', '^')}\n"
            "OBR|1|||VITALS^Patient Vitals\n"
            f"OBX|1|NM|8867-4^Heart Rate||{values['heart_rate']}|bpm|60-100|{self._flag(values['heart_rate'], 60, 100)}|||F\n"
            f"OBX|2|NM|8480-6^Systolic BP||{values['systolic_bp']}|mmHg|90-140|{self._flag(values['systolic_bp'], 90, 140)}|||F\n"
            f"OBX|3|NM|8462-4^Diastolic BP||{values['diastolic_bp']}|mmHg|60-90|{self._flag(values['diastolic_bp'], 60, 90)}|||F\n"
            f"OBX|4|NM|59408-5^Oxygen Saturation||{values['spo2']}|%|95-100|{self._flag(values['spo2'], 95, 100)}|||F\n"
            f"OBX|5|NM|9279-1^Respiratory Rate||{values['respiratory_rate']}|breaths/min|12-20|{self._flag(values['respiratory_rate'], 12, 20)}|||F\n"
            f"OBX|6|NM|8310-5^Body Temperature||{values['temperature_c']}|C|36.5-37.5|{self._flag(values['temperature_c'], 36.5, 37.5)}|||F"
        )

    def _build_lab_message(self, patient: Dict[str, str], payload: Dict[str, object]) -> str:
        values = payload["clinical_values"]
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        msg_id = f"LAB{random.randint(10000, 99999)}"
        return (
            f"MSH|^~\\&|CHEM_ANALYZER|LAB|INTEGRATION_ENGINE|HOSPITAL|{timestamp}||ORU^R01|{msg_id}|P|2.5\n"
            f"PID|1||{patient['patient_id']}^^^HOSPITAL^MR||{patient['patient_name'].upper().replace(' ', '^')}\n"
            "OBR|1|||BMP^Basic Metabolic Panel\n"
            f"OBX|1|NM|2345-7^Glucose||{values['glucose']}|mg/dL|70-110|{self._flag(values['glucose'], 70, 110)}|||F\n"
            f"OBX|2|NM|2951-2^Sodium||{values['sodium']}|mmol/L|135-145|{self._flag(values['sodium'], 135, 145)}|||F\n"
            f"OBX|3|NM|2823-3^Potassium||{values['potassium']}|mmol/L|3.5-5.1|{self._flag(values['potassium'], 3.5, 5.1)}|||F\n"
            f"OBX|4|NM|6690-2^WBC||{values['wbc']}|x10^3/uL|4.0-11.0|{self._flag(values['wbc'], 4.0, 11.0)}|||F"
        )

    def _build_radiology_message(self, patient: Dict[str, str], payload: Dict[str, object]) -> str:
        values = payload["clinical_values"]
        body = {
            "resourceType": "ServiceRequest",
            "id": f"rad-{random.randint(10000,99999)}",
            "status": "active",
            "intent": "order",
            "priority": values["priority"].lower(),
            "subject": {
                "reference": f"Patient/{patient['patient_id']}",
                "display": patient["patient_name"],
            },
            "code": {
                "text": values["procedure"],
            },
            "requester": {
                "display": "ED Ordering Provider",
            },
            "authoredOn": datetime.now().isoformat(timespec="seconds"),
        }
        return json.dumps(body, indent=2)

    @staticmethod
    def _flag(value: float, low: float, high: float) -> str:
        if value < low:
            return "L"
        if value > high:
            return "H"
        return "N"
