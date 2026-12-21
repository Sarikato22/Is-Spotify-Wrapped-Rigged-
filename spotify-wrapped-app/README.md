# Spotify Wrapped Compare

A separate, movable app prototype. The frontend is React + TypeScript; the backend is Python + FastAPI.

## Current flow

1. Explain how to request and download Spotify's extended streaming history.
2. Let a user upload the export ZIP and choose a Wrapped year.
3. Let them enter the Wrapped top lists/minutes when those values are not in the export.
4. Process the ZIP in memory and show Spotify's supplied list beside Proposed-Wrapped.

The first version uses the user's proposed formulas: ignore plays under 10 seconds; score songs and artists with equal stream-count and listening-time percentiles; for albums, estimate album size from tracks present in the export, require at least seven known tracks and five heard tracks, then blend album-minute and track-breadth percentiles. Album eligibility is explicitly approximate because Spotify's full catalog tracklists are not in the export.

## Run locally

Backend (Python 3.11+):

```bash
cd backend
python -m venv .venv
. .venv/bin/activate
pip install -e .
uvicorn app.main:app --reload
```

Frontend (Node 20+):

```bash
cd frontend
npm install
npm run dev
```

The frontend uses `http://localhost:8000` by default; set `VITE_API_URL` to override it.

## Data handling

Uploads are read in memory, never written to disk by the API. The API only reads matching Spotify JSON members from the ZIP. For a public deployment, add explicit retention/privacy copy, request limits at the hosting layer, and review hosting logs before accepting real exports.
