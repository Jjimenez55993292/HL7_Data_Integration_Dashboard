import random
from datetime import datetime
from typing import Dict, List


class DataSimulator:
    def build_event_payload(self, patient: Dict[str, str], modality: Dict[str, str]) -> Dict[str, object]:
        builders = {
            "bedside_monitor": self._build_monitor_payload,
            "lab_analyzer": self._build_lab_payload,
            "radiology_order": self._build_radiology_payload,
        }
        base = builders[modality["key"]](patient)
        base["event_time"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return base

    def _build_monitor_payload(self, patient: Dict[str, str]) -> Dict[str, object]:
        hr = random.randint(58, 118)
        sbp = random.randint(98, 155)
        dbp = random.randint(58, 98)
        spo2 = random.randint(91, 100)
        rr = random.randint(12, 26)
        temp = round(random.uniform(36.2, 38.4), 1)

        severity = "normal"
        if hr > 105 or spo2 < 94 or temp >= 38.0 or sbp > 145:
            severity = "review"

        metrics = {
            "Heart Rate": f"{hr} bpm",
            "Blood Pressure": f"{sbp}/{dbp} mmHg",
            "SpO2": f"{spo2} %",
            "Respiratory Rate": f"{rr} breaths/min",
            "Temperature": f"{temp} C",
        }
        destination_view = [
            {"Observation": "Heart Rate", "Value": str(hr), "Unit": "bpm"},
            {"Observation": "Systolic BP", "Value": str(sbp), "Unit": "mmHg"},
            {"Observation": "Diastolic BP", "Value": str(dbp), "Unit": "mmHg"},
            {"Observation": "SpO2", "Value": str(spo2), "Unit": "%"},
            {"Observation": "Respiratory Rate", "Value": str(rr), "Unit": "breaths/min"},
            {"Observation": "Temperature", "Value": str(temp), "Unit": "C"},
        ]
        return {
            "source_system": "Philips Monitor",
            "destination_system": "Epic Flowsheet",
            "status": "Delivered" if severity == "normal" else "Delivered with review flag",
            "severity": severity,
            "summary": "Bedside vitals acquired, normalized, and routed to the chart.",
            "metrics": metrics,
            "destination_view": destination_view,
            "clinical_values": {
                "heart_rate": hr,
                "systolic_bp": sbp,
                "diastolic_bp": dbp,
                "spo2": spo2,
                "respiratory_rate": rr,
                "temperature_c": temp,
            },
        }

    def _build_lab_payload(self, patient: Dict[str, str]) -> Dict[str, object]:
        glucose = random.randint(78, 225)
        sodium = random.randint(134, 147)
        potassium = round(random.uniform(3.0, 5.8), 1)
        wbc = round(random.uniform(4.1, 14.8), 1)
        severity = "normal"
        if glucose > 180 or potassium < 3.3 or potassium > 5.3 or wbc > 11.5:
            severity = "review"

        metrics = {
            "Glucose": f"{glucose} mg/dL",
            "Sodium": f"{sodium} mmol/L",
            "Potassium": f"{potassium} mmol/L",
            "WBC": f"{wbc} x10^3/uL",
        }
        destination_view = [
            {"Result": "Glucose", "Value": str(glucose), "Unit": "mg/dL"},
            {"Result": "Sodium", "Value": str(sodium), "Unit": "mmol/L"},
            {"Result": "Potassium", "Value": str(potassium), "Unit": "mmol/L"},
            {"Result": "WBC", "Value": str(wbc), "Unit": "x10^3/uL"},
        ]
        return {
            "source_system": "Chemistry Analyzer",
            "destination_system": "LIS Result Inbox",
            "status": "Delivered" if severity == "normal" else "Held for review",
            "severity": severity,
            "summary": "Analyzer output transformed and posted to the results workflow.",
            "metrics": metrics,
            "destination_view": destination_view,
            "clinical_values": {
                "glucose": glucose,
                "sodium": sodium,
                "potassium": potassium,
                "wbc": wbc,
            },
        }

    def _build_radiology_payload(self, patient: Dict[str, str]) -> Dict[str, object]:
        procedures: List[str] = [
            "CT Chest w/ Contrast",
            "MRI Brain w/o Contrast",
            "Ultrasound Abdomen",
            "X-Ray Chest 2 View",
        ]
        priorities = ["Routine", "Urgent", "STAT"]
        procedure = random.choice(procedures)
        priority = random.choice(priorities)
        severity = "review" if priority == "STAT" else "normal"

        metrics = {
            "Requested Exam": procedure,
            "Priority": priority,
            "Ordering Dept": "Emergency Department",
            "Status": "Queued for scheduling",
        }
        destination_view = [
            {"Field": "Order Type", "Value": "Imaging", "Detail": procedure},
            {"Field": "Priority", "Value": priority, "Detail": "Scheduling workflow"},
            {"Field": "Destination", "Value": "RIS / Worklist", "Detail": "Pending"},
        ]
        return {
            "source_system": "CPOE / Ordering App",
            "destination_system": "RIS Worklist",
            "status": "Transformed and queued",
            "severity": severity,
            "summary": "Imaging order converted to a downstream scheduling payload.",
            "metrics": metrics,
            "destination_view": destination_view,
            "clinical_values": {
                "procedure": procedure,
                "priority": priority,
            },
        }
