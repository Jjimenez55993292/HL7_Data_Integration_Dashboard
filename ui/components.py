from datetime import datetime
from typing import Dict, List, Tuple

import pandas as pd
import streamlit as st


STATUS_COLORS = {
    "normal": "#15803d",
    "review": "#b45309",
}


def render_header(title: str, caption: str) -> None:
    st.title(title)
    st.caption(caption)


def render_control_panel(
    patients: List[Dict[str, str]],
    modalities: List[Dict[str, str]],
    default_patient_name: str,
    default_modality_key: str,
    default_interval: int,
) -> Tuple[Dict[str, str], Dict[str, str], int, str]:
    action = "none"
    with st.sidebar:
        st.header("Simulation Controls")

        patient_names = [patient["patient_name"] for patient in patients]
        patient_index = patient_names.index(default_patient_name) if default_patient_name in patient_names else 0
        selected_patient_name = st.selectbox("Patient", patient_names, index=patient_index)
        selected_patient = next(patient for patient in patients if patient["patient_name"] == selected_patient_name)

        modality_labels = [modality["label"] for modality in modalities]
        default_modality_label = next((m["label"] for m in modalities if m["key"] == default_modality_key), modality_labels[0])
        modality_index = modality_labels.index(default_modality_label)
        selected_modality_label = st.selectbox("Scenario", modality_labels, index=modality_index)
        selected_modality = next(modality for modality in modalities if modality["label"] == selected_modality_label)

        interval = st.slider("Refresh interval (seconds)", 2, 10, default_interval)

        st.markdown("### Story this demo tells")
        st.write(
            "A simulated source system creates data, the platform validates and stores it, "
            "then routes a standards-based payload into a downstream clinical workflow."
        )

        c1, c2 = st.columns(2)
        with c1:
            if st.button("Start", use_container_width=True):
                action = "start"
        with c2:
            if st.button("Stop", use_container_width=True):
                action = "stop"

        if st.button("Generate one transaction", use_container_width=True):
            action = "generate_once"

    return selected_patient, selected_modality, interval, action


def render_kpi_row(
    patient: Dict[str, str],
    modality: Dict[str, str],
    running: bool,
    refresh_counter: int,
    current_time: datetime,
) -> None:
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Patient", patient["patient_name"])
    c2.metric("Room", patient["room"])
    c3.metric("Scenario", modality["label"])
    c4.metric("Engine", "Running" if running else "Paused")
    c5.metric("Transactions", str(refresh_counter))
    st.caption(f"Local time: {current_time.strftime('%Y-%m-%d %H:%M:%S')}")


def render_live_metric_panel(latest_event: Dict[str, object], modality: Dict[str, str]) -> None:
    st.subheader("Source System View")
    if not latest_event:
        st.info("No transactions yet. Generate one transaction to populate the dashboard.")
        return

    severity = latest_event["severity"]
    color = STATUS_COLORS.get(severity, "#334155")
    st.markdown(
        f"<div style='padding:0.8rem;border-radius:0.8rem;border:1px solid {color};'>"
        f"<div><strong>Source:</strong> {latest_event['source_system']}</div>"
        f"<div><strong>Standard:</strong> {latest_event['message_standard']}</div>"
        f"<div><strong>Delivery Status:</strong> {latest_event['status']}</div>"
        "</div>",
        unsafe_allow_html=True,
    )

    for label, value in latest_event["metrics"].items():
        st.metric(label, value)


def render_event_summary(latest_event: Dict[str, object]) -> None:
    if not latest_event:
        st.write("No event summary available.")
        return
    st.write(latest_event["summary"])
    st.write(f"Event ID: {latest_event['event_id']}")
    st.write(f"Destination: {latest_event['destination_system']}")
    st.write(f"ACK: {latest_event['ack_status']}")


def render_record_view(latest_event: Dict[str, object]) -> None:
    st.subheader("Database / Downstream View")
    if not latest_event:
        st.write("No stored record yet.")
        return
    df = pd.DataFrame(latest_event["destination_view"])
    st.dataframe(df, use_container_width=True, hide_index=True)


def render_recent_events_table(recent_events: pd.DataFrame) -> None:
    st.subheader("Recent Transactions")
    if recent_events.empty:
        st.write("No transaction history yet.")
        return
    st.dataframe(recent_events, use_container_width=True, hide_index=True)


def render_message_panel(message_text: str, ack_status: str, modality: Dict[str, str]) -> None:
    st.subheader("Payload Viewer")
    st.write(f"Message type: {modality['message_standard']}")
    st.write(f"Latest acknowledgment: {ack_status}")
    if not message_text:
        st.write("Payload will appear here after the first transaction.")
        return
    st.code(message_text, language="json" if modality["message_standard"].startswith("FHIR") else "text")


def render_integration_log(engine_log: List[Dict[str, str]]) -> None:
    st.subheader("Integration Engine Trace")
    if not engine_log:
        st.write("Engine trace will appear here.")
        return
    for item in engine_log:
        icon = "✅" if item["state"] == "done" else "⚠️"
        st.write(f"{icon} {item['step']}: {item['detail']}")


def render_architecture_overview() -> None:
    st.subheader("Architecture Overview")
    st.markdown(
        """
        `Source Device or App`
        -> `Validation Layer`
        -> `SQL Audit Store`
        -> `Message Transformation`
        -> `Integration Engine Routing`
        -> `Downstream Clinical Workflow`
        """
    )


def render_trend_section(history_df: pd.DataFrame, modality: Dict[str, str]) -> None:
    st.subheader("Clinical Trends")

    if history_df.empty:
        st.info("Generate more transactions to populate the patient trend view.")
        return

    st.caption("Rolling patient history based on recently simulated transactions for the selected scenario.")

    if modality["key"] == "bedside_monitor":
        left_chart, right_chart = st.columns(2)

        with left_chart:
            vitals_df = history_df.set_index("event_time")[["heart_rate", "spo2", "respiratory_rate"]]
            st.markdown("#### Vital Sign Trend")
            st.line_chart(vitals_df, use_container_width=True)

        with right_chart:
            secondary_df = history_df.set_index("event_time")[["systolic_bp", "diastolic_bp", "temperature_c"]]
            st.markdown("#### Blood Pressure and Temperature")
            st.line_chart(secondary_df, use_container_width=True)

        st.markdown("#### Trend Data")
        trend_table = history_df[["event_time", "heart_rate", "systolic_bp", "diastolic_bp", "spo2", "respiratory_rate", "temperature_c", "severity"]].copy()
        trend_table["event_time"] = trend_table["event_time"].dt.strftime("%Y-%m-%d %H:%M:%S")
        st.dataframe(trend_table, use_container_width=True, hide_index=True)

    elif modality["key"] == "lab_analyzer":
        left_chart, right_chart = st.columns(2)

        with left_chart:
            lab_df = history_df.set_index("event_time")[["glucose", "sodium", "potassium"]]
            st.markdown("#### Chemistry Panel Trend")
            st.line_chart(lab_df, use_container_width=True)

        with right_chart:
            cbc_df = history_df.set_index("event_time")[["wbc"]]
            st.markdown("#### WBC Trend")
            st.line_chart(cbc_df, use_container_width=True)

        st.markdown("#### Trend Data")
        trend_table = history_df[["event_time", "glucose", "sodium", "potassium", "wbc", "severity"]].copy()
        trend_table["event_time"] = trend_table["event_time"].dt.strftime("%Y-%m-%d %H:%M:%S")
        st.dataframe(trend_table, use_container_width=True, hide_index=True)

    elif modality["key"] == "radiology_order":
        left_chart, right_chart = st.columns(2)

        with left_chart:
            priority_counts = history_df["priority"].value_counts().rename_axis("priority").to_frame("count")
            st.markdown("#### Order Priority Mix")
            st.bar_chart(priority_counts, use_container_width=True)

        with right_chart:
            procedure_counts = history_df["procedure"].value_counts().head(5).rename_axis("procedure").to_frame("count")
            st.markdown("#### Most Common Requested Exams")
            st.bar_chart(procedure_counts, use_container_width=True)

        st.markdown("#### Order History")
        trend_table = history_df[["event_time", "procedure", "priority", "severity", "status"]].copy()
        trend_table["event_time"] = trend_table["event_time"].dt.strftime("%Y-%m-%d %H:%M:%S")
        st.dataframe(trend_table, use_container_width=True, hide_index=True)


def render_footer_notes() -> None:
    st.markdown("### Integration project highlights")
    st.write(
        "This project demonstrates standards-based integration workflows, traceability, modular design, "
        "and multiple clinical data exchange scenarios across simulated healthcare systems."
    )
