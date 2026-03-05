# DNA Fragment Clustering API

A FastAPI app for uploading and parsing TSV/CSV files using pandas.

## Setup

```bash
poetry install
```

## Run

```bash
poetry run uvicorn app.main:app --reload --reload-exclude='.venv'
```

Then open http://127.0.0.1:8000 in your browser.

- **GET /** — Returns an HTML form to upload a TSV or CSV file
- **POST /** — Accepts a file upload, parses it with pandas, and returns the parsed data as JSON
