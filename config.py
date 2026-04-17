import os
from pathlib import Path

APP_TITLE = "Healthcare Integration Operations Dashboard"
APP_CAPTION = (
    "Portfolio demo: source system -> validation -> database -> HL7/FHIR payload -> "
    "integration engine -> downstream charting view"
)
PAGE_ICON = "🧭"
PAGE_LAYOUT = "wide"

DEFAULT_DATA_DIR = os.getenv("DATA_DIR", ".")
DEFAULT_DB_PATH = os.getenv("DB_PATH", str(Path(DEFAULT_DATA_DIR) / "integration_demo.db"))

DB_NAME = DEFAULT_DB_PATH
MAX_RECENT_EVENTS = 12
