import json
import sqlite3
from contextlib import closing
from typing import Any, Dict, List

import pandas as pd

from config import DB_NAME


class IntegrationRepository:
    def __init__(self, db_name: str = DB_NAME) -> None:
        self.db_name = db_name
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self.db_name, check_same_thread=False)

    def _init_db(self) -> None:
        with closing(self._connect()) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS integration_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    event_id TEXT,
                    event_time TEXT,
                    patient_id TEXT,
                    patient_name TEXT,
                    room TEXT,
                    modality_key TEXT,
                    modality_label TEXT,
                    message_standard TEXT,
                    source_system TEXT,
                    destination_system TEXT,
                    status TEXT,
                    severity TEXT,
                    ack_status TEXT,
                    summary TEXT,
                    message_text TEXT,
                    metrics_json TEXT,
                    destination_view_json TEXT,
                    clinical_values_json TEXT
                )
                """
            )

            cursor.execute("PRAGMA table_info(integration_events)")
            columns = [row[1] for row in cursor.fetchall()]
            if "clinical_values_json" not in columns:
                cursor.execute("ALTER TABLE integration_events ADD COLUMN clinical_values_json TEXT")

            conn.commit()

    def insert_event(self, event: Dict[str, Any]) -> None:
        payload = event.copy()
        payload["metrics_json"] = json.dumps(payload.pop("metrics"))
        payload["destination_view_json"] = json.dumps(payload.pop("destination_view"))
        payload["clinical_values_json"] = json.dumps(payload.pop("clinical_values", {}))

        with closing(self._connect()) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO integration_events (
                    event_id, event_time, patient_id, patient_name, room,
                    modality_key, modality_label, message_standard,
                    source_system, destination_system, status, severity,
                    ack_status, summary, message_text, metrics_json,
                    destination_view_json, clinical_values_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    payload["event_id"],
                    payload["event_time"],
                    payload["patient_id"],
                    payload["patient_name"],
                    payload["room"],
                    payload["modality_key"],
                    payload["modality_label"],
                    payload["message_standard"],
                    payload["source_system"],
                    payload["destination_system"],
                    payload["status"],
                    payload["severity"],
                    payload["ack_status"],
                    payload["summary"],
                    payload["message_text"],
                    payload["metrics_json"],
                    payload["destination_view_json"],
                    payload["clinical_values_json"],
                ),
            )
            conn.commit()

    def get_recent_events(self, limit: int = 12) -> pd.DataFrame:
        query = """
            SELECT event_time, event_id, patient_name, room, modality_label,
                   message_standard, status, severity, ack_status, source_system,
                   destination_system, summary
            FROM integration_events
            ORDER BY id DESC
            LIMIT ?
        """
        with closing(self._connect()) as conn:
            return pd.read_sql_query(query, conn, params=(limit,))

    def get_patient_history(
        self,
        patient_id: str,
        modality_key: str,
        limit: int = 24,
    ) -> pd.DataFrame:
        query = """
            SELECT event_time, severity, status, clinical_values_json
            FROM integration_events
            WHERE patient_id = ? AND modality_key = ?
            ORDER BY id DESC
            LIMIT ?
        """
        with closing(self._connect()) as conn:
            df = pd.read_sql_query(query, conn, params=(patient_id, modality_key, limit))

        if df.empty:
            return df

        parsed_rows: List[Dict[str, Any]] = []
        for _, row in df.iterrows():
            values = json.loads(row["clinical_values_json"] or "{}")
            values["event_time"] = row["event_time"]
            values["severity"] = row["severity"]
            values["status"] = row["status"]
            parsed_rows.append(values)

        history_df = pd.DataFrame(parsed_rows)
        history_df["event_time"] = pd.to_datetime(history_df["event_time"])
        history_df = history_df.sort_values("event_time")
        return history_df
