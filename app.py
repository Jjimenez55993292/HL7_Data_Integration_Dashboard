import time
from datetime import datetime

import streamlit as st

from config import APP_TITLE, APP_CAPTION, PAGE_ICON, PAGE_LAYOUT
from data.seeds import MODALITIES, PATIENTS
from repository.db import IntegrationRepository
from services.integration_service import IntegrationService
from services.workflow import build_workflow_steps
from ui.components import (
    render_architecture_overview,
    render_control_panel,
    render_event_summary,
    render_footer_notes,
    render_header,
    render_integration_log,
    render_kpi_row,
    render_live_metric_panel,
    render_message_panel,
    render_recent_events_table,
    render_record_view,
    render_trend_section,
)

st.set_page_config(page_title=APP_TITLE, page_icon=PAGE_ICON, layout=PAGE_LAYOUT)


def initialize_state() -> None:
    defaults = {
        "running": False,
        "refresh_counter": 0,
        "selected_patient_name": PATIENTS[0]["patient_name"],
        "selected_modality": MODALITIES[0]["key"],
        "selected_interval": 3,
        "latest_event": None,
        "engine_log": [],
        "message_text": "",
        "ack_status": "Not generated yet",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


initialize_state()
repository = IntegrationRepository()
service = IntegrationService(repository=repository)

render_header(APP_TITLE, APP_CAPTION)

selected_patient, selected_modality, interval, action = render_control_panel(
    patients=PATIENTS,
    modalities=MODALITIES,
    default_patient_name=st.session_state.selected_patient_name,
    default_modality_key=st.session_state.selected_modality,
    default_interval=st.session_state.selected_interval,
)

st.session_state.selected_patient_name = selected_patient["patient_name"]
st.session_state.selected_modality = selected_modality["key"]
st.session_state.selected_interval = interval

if action == "start":
    st.session_state.running = True
elif action == "stop":
    st.session_state.running = False
elif action == "generate_once":
    event = service.process_event(selected_patient, selected_modality)
    st.session_state.latest_event = event
    st.session_state.engine_log = build_workflow_steps(event)
    st.session_state.message_text = event["message_text"]
    st.session_state.ack_status = event["ack_status"]
    st.session_state.refresh_counter += 1

if st.session_state.running:
    event = service.process_event(selected_patient, selected_modality)
    st.session_state.latest_event = event
    st.session_state.engine_log = build_workflow_steps(event)
    st.session_state.message_text = event["message_text"]
    st.session_state.ack_status = event["ack_status"]
    st.session_state.refresh_counter += 1

recent_events = repository.get_recent_events(limit=12)
patient_history = repository.get_patient_history(
    patient_id=selected_patient["patient_id"],
    modality_key=selected_modality["key"],
    limit=24,
)
latest_event = st.session_state.latest_event

render_kpi_row(
    patient=selected_patient,
    modality=selected_modality,
    running=st.session_state.running,
    refresh_counter=st.session_state.refresh_counter,
    current_time=datetime.now(),
)

left, center, right = st.columns([1.2, 1.35, 1.45])

with left:
    render_live_metric_panel(latest_event, selected_modality)
    st.markdown("### Process Snapshot")
    render_event_summary(latest_event)

with center:
    render_record_view(latest_event)
    render_recent_events_table(recent_events)

with right:
    render_message_panel(
        message_text=st.session_state.message_text,
        ack_status=st.session_state.ack_status,
        modality=selected_modality,
    )
    render_integration_log(st.session_state.engine_log)

st.markdown("---")
render_trend_section(patient_history, selected_modality)

st.markdown("---")
render_architecture_overview()
render_footer_notes()

if st.session_state.running:
    time.sleep(interval)
    st.rerun()
