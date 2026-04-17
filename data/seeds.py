PATIENTS = [
    {"patient_id": "100245", "patient_name": "John Doe", "room": "ICU-101"},
    {"patient_id": "100782", "patient_name": "Maria Lopez", "room": "ICU-102"},
    {"patient_id": "101114", "patient_name": "James Carter", "room": "ICU-103"},
    {"patient_id": "101315", "patient_name": "Alicia Nguyen", "room": "ED-204"},
]

MODALITIES = [
    {
        "key": "bedside_monitor",
        "label": "Bedside Monitor",
        "message_standard": "HL7 v2 ORU^R01",
        "description": "Vitals from monitor to charted flowsheet",
    },
    {
        "key": "lab_analyzer",
        "label": "Lab Analyzer",
        "message_standard": "HL7 v2 ORU^R01",
        "description": "Instrument results routed to LIS/EHR",
    },
    {
        "key": "radiology_order",
        "label": "Radiology Order",
        "message_standard": "FHIR ServiceRequest",
        "description": "Imaging order transformed for downstream workflow",
    },
]
