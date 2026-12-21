from __future__ import annotations

from collections import Counter, defaultdict
from math import ceil
from typing import Any


def _percentiles(values: list[float]) -> list[float]:
    """Average-tie ranks on a 0..1 scale."""
    n = len(values)
    if n == 1:
        return [1.0]
    ordered = sorted(enumerate(values), key=lambda pair: pair[1])
    out = [0.0] * n
    i = 0
    while i < n:
        j = i + 1
        while j < n and ordered[j][1] == ordered[i][1]:
            j += 1
        rank = ((i + 1) + j) / 2
        for k in range(i, j):
            out[ordered[k][0]] = rank / n
        i = j
    return out


def _ranked_labels(labels: list[str]) -> list[dict[str, Any]]:
    return [{"rank": index, "label": label} for index, label in enumerate(labels[:5], 1)]


def _weighted_rank(items: list[dict], stream_key: str, minute_key: str) -> list[dict]:
    if not items:
        return []
    stream_pct = _percentiles([float(x[stream_key]) for x in items])
    minute_pct = _percentiles([float(x[minute_key]) for x in items])
    for item, p_stream, p_minute in zip(items, stream_pct, minute_pct):
        item["score"] = round((p_stream + p_minute) / 2, 4)
    ranked = sorted(items, key=lambda x: (x["score"], x[stream_key], x[minute_key]), reverse=True)[:5]
    for rank, item in enumerate(ranked, 1):
        item["rank"] = rank
    return ranked


def analyze(rows: list[dict], catalog: dict[str, set[str]], wrapped: dict[str, Any] | None,
            wrapped_minutes: float | None) -> dict:
    listened = [row for row in rows if row["ms"] >= 10_000]
    artist_data: dict[str, dict] = {}
    song_data: dict[tuple[str, str], dict] = {}
    album_track_minutes: dict[tuple[str, str], float] = defaultdict(float)
    for row in listened:
        artist = artist_data.setdefault(row["artist"], {"label": row["artist"], "streams": 0, "minutes": 0.0})
        artist["minutes"] += row["ms"] / 60_000
        if row["ms"] > 30_000:
            artist["streams"] += 1
        key = (row["track"], row["artist"])
        song = song_data.setdefault(key, {"label": f"{row['track']} — {row['artist']}", "streams": 0, "minutes": 0.0})
        song["minutes"] += row["ms"] / 60_000
        if row["ms"] > 30_000:
            song["streams"] += 1
        if row["album"]:
            album_track_minutes[(row["album"], row["track"])] += row["ms"] / 60_000

    proposed_artists = _weighted_rank(list(artist_data.values()), "streams", "minutes")
    proposed_songs = _weighted_rank(list(song_data.values()), "streams", "minutes")

    albums: dict[str, dict] = {}
    for (album, track), minutes in album_track_minutes.items():
        entry = albums.setdefault(album, {"label": album, "minutes": 0.0, "tracks_heard": 0})
        entry["minutes"] += minutes
        entry["tracks_heard"] += 1
    albums = {name: item for name, item in albums.items()
              if len(catalog.get(name, set())) >= 7 and item["tracks_heard"] >= 5}
    if albums:
        names = list(albums)
        minute_pct = _percentiles([albums[name]["minutes"] for name in names])
        breadth_pct = _percentiles([albums[name]["tracks_heard"] for name in names])
        for name, mp, bp in zip(names, minute_pct, breadth_pct):
            albums[name]["score"] = round((mp + bp) / 2, 4)
    proposed_albums = sorted(albums.values(), key=lambda x: (x["score"], x["tracks_heard"], x["minutes"]), reverse=True)[:5]
    for rank, item in enumerate(proposed_albums, 1):
        item["rank"] = rank

    wrapped = wrapped or {}
    wrapped_artists = _ranked_labels(wrapped.get("artists", []))
    wrapped_songs = _ranked_labels(wrapped.get("songs", []))
    wrapped_albums = _ranked_labels(wrapped.get("albums", []))
    history_minutes = sum(row["ms"] for row in rows) / 60_000
    return {
        "minutes": {"wrapped": _ranked_labels([f"{wrapped_minutes:,.0f} minutes"] if wrapped_minutes is not None else []),
                    "proposed": _ranked_labels([f"{history_minutes:,.0f} minutes"])},
        "artists": {"wrapped": wrapped_artists, "proposed": proposed_artists},
        "songs": {"wrapped": wrapped_songs, "proposed": proposed_songs},
        "albums": {"wrapped": wrapped_albums, "proposed": proposed_albums},
    }
