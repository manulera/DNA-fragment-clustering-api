from pathlib import Path

import pandas as pd
from fastapi import FastAPI, File, UploadFile
from fastapi.responses import HTMLResponse

app = FastAPI()

TEMPLATES_DIR = Path(__file__).parent / "templates"


@app.get("/", response_class=HTMLResponse)
def get_upload_form():
    """Return the HTML form for submitting TSV/CSV files."""
    html_path = TEMPLATES_DIR / "upload.html"
    return HTMLResponse(content=html_path.read_text())


@app.post("/")
def upload_file(file: UploadFile = File(...)):
    """Read and parse the uploaded TSV or CSV file using pandas."""
    filename = file.filename or ""
    suffix = Path(filename).suffix.lower()

    if suffix == ".csv":
        df = pd.read_csv(file.file)
    elif suffix in (".tsv", ".txt"):
        df = pd.read_csv(file.file, sep="\t")
    else:
        # Try CSV first, fall back to TSV
        file.file.seek(0)
        try:
            df = pd.read_csv(file.file)
        except Exception:
            file.file.seek(0)
            df = pd.read_csv(file.file, sep="\t")

    return {
        "filename": filename,
        "rows": len(df),
        "columns": list(df.columns),
        "data": df.to_dict(orient="records"),
    }
