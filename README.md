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

1. Bedside Monitor -> HL7 ORU^R01 -> Integration Engine -> EHR Flowsheet
2. Lab Analyzer -> HL7 ORU^R01 -> Integration Engine -> Lab Results View
3. Radiology Order -> FHIR ServiceRequest -> Integration Engine -> Imaging Worklist View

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
- Docker
- Fly.io deployment configuration

## Local Run

### 1. Create and activate a virtual environment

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

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the Streamlit app

```bash
streamlit run app.py
```

### 4. Open the app

```text
http://localhost:8501
```

## Fly.io Deployment

This project now includes:

- `Dockerfile`
- `fly.toml`
- `start.sh`
- `.dockerignore`

### 1. Install flyctl

macOS with Homebrew:

```bash
brew install flyctl
```

Linux:

```bash
curl -L https://fly.io/install.sh | sh
```

Windows PowerShell:

```powershell
pwsh -Command "iwr https://fly.io/install.ps1 -useb | iex"
```

### 2. Sign in to Fly.io

```bash
fly auth signup
```

or

```bash
fly auth login
```

### 3. Deploy from the project folder

```bash
fly launch
```

If Fly detects the existing `fly.toml`, keep it and continue.

Then deploy:

```bash
fly deploy
```

### 4. Open the deployed app

```bash
fly apps open
```

### 5. Check status

```bash
fly status
```

## Important Fly.io Notes

- The app is configured to listen on `0.0.0.0:8080` through `start.sh`, which matches the `internal_port = 8080` value in `fly.toml`.
- The included `fly.toml` uses a Dockerfile-based deployment.
- By default, SQLite will work, but data stored on the root filesystem can be lost on redeploy or restart.
- If you want the SQLite database to persist, create a Fly volume and uncomment the `[mounts]` section in `fly.toml`.

## Optional Persistent SQLite Setup

Create a volume:

```bash
fly volumes create hl7_data --region lax --size 1
```

Then uncomment this section in `fly.toml`:

```toml
[mounts]
  source = "hl7_data"
  destination = "/data"
```

The app already uses:

```text
DB_PATH=/data/integration_demo.db
```

so once the volume is mounted, the database file will persist across deploys and restarts.

## Suggested Talking Points

When presenting this project, you can explain:

- why HL7 ORU^R01 is appropriate for observation and result workflows
- how an integration engine validates, maps, and routes messages
- how a database layer can support persistence, auditing, or troubleshooting
- how downstream systems consume structured clinical data
- the difference between an HL7 v2 result workflow and a FHIR-based order workflow
- how the same dashboard can be containerized and deployed to the cloud for demonstration

## Notes

This is a simulation project for demonstration and portfolio purposes.

It is not intended for live clinical use and does not connect to real patient systems.
