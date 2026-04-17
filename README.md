# Healthcare Integration Dashboard

A professional Streamlit project that simulates healthcare data exchange workflows across common clinical integration scenarios.

This project is designed to demonstrate practical understanding of interface workflows, message generation, routing, traceability, and downstream system views in a healthcare IT environment.

## Project Purpose

This dashboard was built as a portfolio-style project to showcase knowledge relevant to healthcare integration, interface support, and implementation roles.

It demonstrates:

- simulated source system data generation
- message creation using healthcare exchange formats
- persistence to a local database
- routing and processing steps through a simulated integration engine
- downstream presentation similar to an EHR or receiving system
- modular Python project structure

## Integration Scenarios Included

The project includes multiple example workflows to show broader standards awareness and system understanding:

1. Bedside Monitor -> HL7 ORU^R01 -> Integration Engine -> EHR Flowsheet
2. Lab Analyzer -> HL7 ORU^R01 -> Integration Engine -> Lab Results View
3. Radiology Order -> FHIR ServiceRequest -> Integration Engine -> Imaging Worklist View

These scenarios help demonstrate familiarity with common healthcare interoperability concepts such as:

- HL7 v2 messaging
- FHIR resources
- clinical observations and orders
- interface mapping and validation
- routing logic
- audit and traceability concepts

## Project Structure

```text
integration_dashboard_project_with_readme/
├── app.py
├── README.md
├── requirements.txt
├── config/
│   └── settings.py
├── data/
│   ├── sample_patients.py
│   └── sample_results.py
├── db/
│   └── database.py
├── models/
│   └── message_models.py
├── services/
│   ├── engine_service.py
│   ├── fhir_service.py
│   ├── hl7_service.py
│   └── simulation_service.py
└── ui/
    ├── components.py
    └── pages.py
```

## Key Features

- professional multi-file code structure
- reusable service-based design
- Streamlit dashboard interface
- simulated database layer
- generated HL7 and FHIR payloads
- integration engine processing steps
- recent message and event visibility
- scenario-based workflow presentation
- rolling patient trend charts for a more realistic operational dashboard

## Technology Stack

- Python
- Streamlit
- SQLite
- Pandas

## How to Run

### 1. Open the project folder

Use the folder directly or unzip the archive first.

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```cmd
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the Streamlit app

```bash
streamlit run app.py
```

### 5. Open the local app in your browser

Typical local address:

```text
http://localhost:8501
```

## How to Use the Dashboard

1. Launch the app.
2. Select an integration scenario.
3. Generate a sample transaction or start the simulation.
4. Review the source data, database layer, generated message, engine processing, downstream view, and rolling patient trend charts.
5. Use the workflow sections to explain the end-to-end data movement.

## What This Project Demonstrates

This project helps communicate understanding of:

- source system data capture
- message formatting
- validation and transformation concepts
- interface engine flow
- downstream application consumption
- logging and traceability
- modular Python application design

## Suggested Talking Points

When presenting this project, you can explain:

- why HL7 ORU^R01 is appropriate for observation and result workflows
- how an integration engine validates, maps, and routes messages
- how a database layer can support persistence, auditing, or troubleshooting
- how downstream systems consume structured clinical data
- the difference between an HL7 v2 result workflow and a FHIR-based order workflow
- how this demo could be extended with ACK/NACK handling, retries, error queues, and channel configuration

## Possible Future Enhancements

- ACK and NACK simulation
- retry queue and failed message handling
- interface mapping configuration screen
- message search and audit filters
- dashboard analytics for volume and failures
- exportable logs and reports

## Notes

This is a simulation project for demonstration and portfolio purposes.

It is not intended for live clinical use and does not connect to real patient systems.
