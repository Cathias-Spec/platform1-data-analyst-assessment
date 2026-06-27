DROP TABLE IF EXISTS camera_issues;
DROP TABLE IF EXISTS cameras;
DROP TABLE IF EXISTS suburbs;

CREATE TABLE suburbs (
    suburb_id INTEGER PRIMARY KEY AUTOINCREMENT,
    suburb_name TEXT NOT NULL UNIQUE
);

CREATE TABLE cameras (
    camera_id INTEGER PRIMARY KEY AUTOINCREMENT,
    camera_ref TEXT NOT NULL UNIQUE,
    camera_name TEXT,
    model TEXT,
    firmware TEXT,
    internal_ip TEXT,
    suburb_id INTEGER,
    integrated TEXT,
    is_online INTEGER DEFAULT 0,
    is_offline INTEGER DEFAULT 0,
    calculated_status TEXT,
    last_record_date TEXT,
    reads_1hr INTEGER,
    device_receiving_status TEXT,
    device_sending_status TEXT,
    FOREIGN KEY (suburb_id) REFERENCES suburbs(suburb_id)
);

CREATE TABLE camera_issues (
    issue_id INTEGER PRIMARY KEY AUTOINCREMENT,
    camera_id INTEGER NOT NULL,
    issue_type TEXT,
    issue_notes TEXT,
    date_noted TEXT,
    recommended_action TEXT,
    issue_status TEXT,
    result TEXT,
    priority TEXT,
    field_feedback TEXT,
    field_feedback_date TEXT,
    field_recommendation TEXT,
    FOREIGN KEY (camera_id) REFERENCES cameras(camera_id)
);
