from __future__ import annotations

import json
import os
from typing import Annotated

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from app.schemas import AnalysisResponse
from app.services.export_reader import read_history_zip
from app.services.formulas import analyze

app = FastAPI(title="Spotify Wrapped Compare API", version="0.1.0")
allowed_origins = os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",")
app.add_middleware(CORSMiddleware, allow_origins=allowed_origins,
                   allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["*"])
MAX_UPLOAD_BYTES = 50 * 1024 * 1024


def _parse_list(value: str) -> list[str]:
    if not value.strip():
        return []
    try:
        parsed = json.loads(value)
        if isinstance(parsed, list):
            return [str(item).strip() for item in parsed if str(item).strip()]
    except json.JSONDecodeError:
        pass
    return [line.strip() for line in value.splitlines() if line.strip()]


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/analyze", response_model=AnalysisResponse)
async def analyze_export(
    file: Annotated[UploadFile, File(description="Spotify extended streaming history ZIP")],
    year: Annotated[int, Form()],
    wrapped_minutes: Annotated[float | None, Form()] = None,
    wrapped_artists: Annotated[str, Form()] = "",
    wrapped_songs: Annotated[str, Form()] = "",
    wrapped_albums: Annotated[str, Form()] = "",
) -> dict:
    if year not in {2025, 2026}:
        raise HTTPException(status_code=400, detail="Choose 2025 or 2026 for this prototype.")
    if file.content_type not in {"application/zip", "application/x-zip-compressed", "application/octet-stream"}:
        raise HTTPException(status_code=400, detail="Upload the Spotify data export ZIP file.")
    payload = await file.read(MAX_UPLOAD_BYTES + 1)
    if len(payload) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="ZIP exceeds the 50 MB upload limit.")
    try:
        rows, catalog = read_history_zip(payload, year)
        wrapped = {"artists": _parse_list(wrapped_artists), "songs": _parse_list(wrapped_songs),
                   "albums": _parse_list(wrapped_albums)}
        result = analyze(rows, catalog, wrapped, wrapped_minutes)
    except (ValueError, json.JSONDecodeError) as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    result.update({"year": year, "window": f"Jan 1–Nov 15, {year} (America/Denver)",
                   "notes": ["Uploads are processed in memory and are not saved by this API.",
                             "Album track counts are estimated from tracks found in the supplied export.",
                             "Artist ranking uses the credited artist name; Spotify collaboration weights are not present in the export."]})
    return result
