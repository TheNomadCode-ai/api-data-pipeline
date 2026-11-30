# API Data Pipeline

A Python-based data pipeline that extracts data from an API, validates and transforms records, quarantines invalid data, and loads valid records into PostgreSQL.

## Pipeline Overview

1. **Extract** — Fetch post data from the JSONPlaceholder API.
2. **Validate & Transform** — Validate incoming records and transform them into a database-ready structure.
3. **Quarantine** — Separate invalid records and record rejection reasons.
4. **Load** — Load valid records into PostgreSQL using an upsert strategy.
5. **Logging & Error Handling** — Log pipeline execution, errors, and processing information.

## Tech Stack

- Python
- PostgreSQL
- Requests
- pytest
- Git

## Project Structure

```text
api_pipeline_project/
├── apitings.py
├── db_connection.py
├── test_apitings.py
├── .gitignore
└── README.md
```

## Testing

Tests are written using pytest to verify data transformation, validation, quarantine behavior, and exception handling.

Run tests with:

```bash
pytest -v
```

## Purpose

This project was built as a hands-on learning project to practice Python-based data pipeline development, data quality validation, PostgreSQL loading, exception handling, logging, and testing.