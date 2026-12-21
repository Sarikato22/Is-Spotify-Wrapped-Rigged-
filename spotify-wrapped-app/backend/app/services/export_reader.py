from __future__ import annotations

import json
import re
import zipfile
from datetime import datetime
from io import BytesIO
from zoneinfo import ZoneInfo

LOCAL_TZ = ZoneInfo("America/Denver")
AUDIO_FILE = re.compile(r"(?:^|/)Streaming_History_Audio_\d+(?:_\d+)?\.json$")
MAX_UNCOMPRESSED_BYTES = 100 * 1024 * 1024
MAX_MEMBERS = 2_000


def read_history_zip(payload: bytes, year: int) -> tuple[list[dict], dict[str, set[str]]]:
    try:
        archive = zipfile.ZipFile(BytesIO(payload))
    except zipfile.BadZipFile as exc:
        raise ValueError("That file is not a valid ZIP archive.") from exc

    infos = archive.infolist()
    if len(infos) > MAX_MEMBERS or sum(info.file_size for info in infos) > MAX_UNCOMPRESSED_BYTES:
        raise ValueError("The export is larger than this prototype currently accepts.")

    history_rows: list[dict] = []
    catalog: dict[str, set[str]] = {}
    for info in infos:
        if not AUDIO_FILE.search(info.filename):
            continue
        with archive.open(info) as member:
            content = json.load(member)
        if not isinstance(content, list):
            continue
        for row in content:
            album = row.get("master_metadata_album_album_name")
            track = row.get("master_metadata_track_name")
            artist = row.get("master_metadata_album_artist_name")
            if album and track:
                catalog.setdefault(album, set()).add(track)
            if not row.get("ts") or not track or not artist:
                continue
            try:
                played_at = datetime.fromisoformat(row["ts"].replace("Z", "+00:00")).astimezone(LOCAL_TZ)
                ms = max(0, int(row.get("ms_played") or 0))
            except (ValueError, TypeError):
                continue
            if played_at.year == year and played_at.month <= 11 and (played_at.month < 11 or played_at.day <= 15):
                history_rows.append({"track": track, "artist": artist, "album": album,
                                     "track_uri": row.get("spotify_track_uri"), "ms": ms})
    if not history_rows:
        raise ValueError(f"No music history found for {year} through November 15.")
    return history_rows, catalog
