import sqlite3
from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
CSV_PATH = BASE_DIR / "data" / "camera_data.csv"
DB_PATH = BASE_DIR / "camera_monitoring.db"
CREATE_TABLES_SQL = BASE_DIR / "sql" / "01_create_tables.sql"


def clean_text(value):
    if pd.isna(value):
        return None
    value = str(value).strip()
    return value if value else None


def clean_suburb(value):
    value = clean_text(value)

    if value is None:
        return None

    value = value.upper().replace(" ", "")

    corrections = {
        "SUBURB-A": "Suburb-A",
        "SUBURB-B": "Suburb-B",
        "SUBURB-C": "Suburb-C",
        "SUBURB-D": "Suburb-D",
        "SUBURBD": "Suburb-D",
        "SUBURB-E": "Suburb-E",
        "SUURB-E": "Suburb-E",
        "SUBURB-F": "Suburb-F",
        "SUBURBF": "Suburb-F",
        "SUBURB-": "Unknown"
    }

    return corrections.get(value, value.title())


def yes_no_to_int(value):
    value = clean_text(value)
    if value is None:
        return 0
    return 1 if value.upper() == "YES" else 0


def main():
    print("Reading CSV file...")
    df = pd.read_csv(CSV_PATH)

    print("Original columns:")
    print(list(df.columns))

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("#", "")
        .str.replace("/", "_")
    )

    print("Cleaned columns:")
    print(list(df.columns))

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    with open(CREATE_TABLES_SQL, "r", encoding="utf-8") as f:
        cursor.executescript(f.read())

    # Load suburbs
    suburbs = df[["suburb"]].dropna().drop_duplicates()

    for _, row in suburbs.iterrows():
        suburb = clean_suburb(row["suburb"])

        if suburb is None:
            continue

        cursor.execute(
            "INSERT OR IGNORE INTO suburbs (suburb_name) VALUES (?)",
            (suburb,)
        )

    # Load cameras
    cameras = df.drop_duplicates(subset=["ref"])

    for _, row in cameras.iterrows():
        suburb = clean_suburb(row.get("suburb"))

        if suburb is None:
            continue

        cursor.execute(
            "SELECT suburb_id FROM suburbs WHERE suburb_name = ?",
            (suburb,)
        )
        suburb_result = cursor.fetchone()

        if suburb_result is None:
            continue

        suburb_id = suburb_result[0]

        cursor.execute(
            """
            INSERT OR REPLACE INTO cameras (
                camera_ref,
                camera_name,
                model,
                firmware,
                internal_ip,
                suburb_id,
                integrated,
                is_online,
                is_offline,
                calculated_status,
                last_record_date,
                reads_1hr,
                device_receiving_status,
                device_sending_status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                clean_text(row.get("ref")),
                clean_text(row.get("camera_name")),
                clean_text(row.get("model")),
                clean_text(row.get("firmware")),
                clean_text(row.get("internal_ip")),
                suburb_id,
                clean_text(row.get("integrated")),
                yes_no_to_int(row.get("online")),
                yes_no_to_int(row.get("offline")),
                clean_text(row.get("calculated_status")),
                clean_text(row.get("last_record_date")),
                row.get("reads_1hr") if not pd.isna(row.get("reads_1hr")) else None,
                clean_text(row.get("device_receiving_status")),
                clean_text(row.get("device_sending_status")),
            )
        )

    issue_columns = {
        "focus_or_zoom": "Focus or Zoom",
        "issue_moisture": "Moisture",
        "additional_input": "Additional Input",
        "initial_issue_escalated": "Initial Issue Escalated",
    }

    for _, row in df.iterrows():
        camera_ref = clean_text(row.get("ref"))

        cursor.execute(
            "SELECT camera_id FROM cameras WHERE camera_ref = ?",
            (camera_ref,)
        )
        result = cursor.fetchone()

        if result is None:
            continue

        camera_id = result[0]

        for column_name, issue_type in issue_columns.items():
            issue_value = clean_text(row.get(column_name))

            if issue_value and issue_value.upper() not in ["NO", "FALSE", "0"]:
                cursor.execute(
                    """
                    INSERT INTO camera_issues (
                        camera_id,
                        issue_type,
                        issue_notes,
                        date_noted,
                        recommended_action,
                        issue_status,
                        result,
                        priority,
                        field_feedback,
                        field_feedback_date,
                        field_recommendation
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        camera_id,
                        issue_type,
                        clean_text(row.get("issue_notes")),
                        clean_text(row.get("date_noted")),
                        clean_text(row.get("p1_recommended_action")),
                        clean_text(row.get("status")),
                        clean_text(row.get("result")),
                        clean_text(row.get("level_of_priority")),
                        clean_text(row.get("field_feedback")),
                        clean_text(row.get("field_feedback_date")),
                        clean_text(row.get("field_recommendation")),
                    )
                )

    conn.commit()
    conn.close()

    print("Database created and data loaded successfully.")
    print(f"Database path: {DB_PATH}")


if __name__ == "__main__":
    main()