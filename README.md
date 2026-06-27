
# Platform1 Camera Monitoring - Data Analyst Technical Task

## Overview

This project restructures a flat camera monitoring spreadsheet into a normalized relational database suitable for reporting and analytics.

The solution consists of:

- Database design using SQLite
- SQL queries for reporting
- Python ETL script for cleaning and loading data
- Documentation of assumptions and data quality improvements

---

## Project Structure

```
platform1-camera-task/
│
├── data/
│   ├── Dummy Report Data_June 2026_V01.xlsx
│   └── camera_data.csv
│
├── scripts/
│   └── load_camera_data.py
│
├── sql/
│   ├── 01_create_tables.sql
│   └── 02_queries.sql
│
├── camera_monitoring.db
├── requirements.txt
└── README.md
```

---

## Database Design

The original spreadsheet mixed several different types of information into a single table:

- Camera master information
- Live operational status
- Issue tracking
- Maintenance information

To improve data quality and reporting, the data was separated into three tables.

### suburbs

Stores unique suburb names.

### cameras

Stores one record per camera including:

- Camera reference
- Camera name
- Model
- Firmware
- Internal IP
- Status
- Online/Offline indicators

### camera_issues

Stores camera issues independently.

A single camera can have multiple issues over time, therefore a one-to-many relationship was used.

---

## Data Cleaning Performed

The Python ETL performs the following cleaning:

- Removed leading and trailing spaces
- Standardised column names
- Converted spaces to underscores
- Removed duplicate cameras
- Standardised suburb names
- Corrected inconsistent suburb spellings
- Converted YES/NO values into Boolean indicators (1/0)
- Loaded only valid issue records
- Normalised the spreadsheet into relational tables

Examples of corrected suburb values:

- SuburbD → Suburb-D
- SUURB-E → Suburb-E
- SuburbE → Suburb-E

---

## SQL Queries Implemented

The following reporting queries were created:

1. Number of online and offline cameras per suburb.

2. Cameras with more than one issue.

3. Suburbs containing more than three offline cameras.

4. List all cameras, including those without recorded issues.

---

## Assumptions

The following assumptions were made:

- Camera REF uniquely identifies each camera.
- One camera can have multiple issues.
- Cameras without issue records are considered operational.
- YES and NO values represent Boolean fields.
- Some suburb names contained typing inconsistencies and were standardised during loading.

---

## How to Run

Install dependencies

```bash
pip install -r requirements.txt
```

Load the data

```bash
python scripts/load_camera_data.py
```

The SQLite database will be created automatically as:

```
camera_monitoring.db
```

---

## Tools Used

- Python 3
- Pandas
- SQLite
- SQL
- VS Code

---

## Improvements With More Time

If this were a production solution, I would additionally:

- Implement lookup tables for camera models and statuses.
- Add audit logging and load history.
- Validate IP address formats.
- Implement incremental loading instead of full reloads.
- Add automated unit tests.
- Create Power BI dashboards for operational reporting.
- Introduce indexes to improve query performance.
- Build a scheduled ETL pipeline using Airflow or similar orchestration tools.

---

## Outcome

The final solution transforms an unstructured operational spreadsheet into a clean relational database that supports reliable reporting and future analytics while reducing redundancy and improving data quality.
=======
# platform1-data-analyst-assessment
Technical assessment demonstrating database design, SQL analysis, and Python ETL for camera monitoring data.
>>>>>>> 45b63d92d4a747358ff329acf54d6a4dac18fc4c
