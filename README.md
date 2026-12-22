# Exploring Spotify Wrapped

This repository is for exploring how Spotify Wrapped compares with the listening history in a Spotify data export. It contains personal analysis notebooks and experiments with a proposed ranking formula. The comparison app has moved to a separate repository; a link will be added here when it is ready to share.

## Notebooks

- **`Spotify_Wrapped_2025.ipynb`** compares the 2025 Wrapped summary with the 2025 extended streaming history. It looks at minutes, artists, songs, and albums. History timestamps are converted to `America/Denver` and filtered to January 1 through November 15, matching Wrapped’s listening window.
- **`Spotify_Analysis_2026.ipynb`** compares the 2026 Wrapped summary with listening history from January 1 through November 15, 2026. Spotify’s 2026 Wrapped file was not present in the export, so this notebook uses the Wrapped values supplied manually: top artists, songs, albums, and 10,126 minutes.
- **`Suggested_Wrapped_Formula.ipynb`** explores a proposed scoring method for songs, artists, and albums across 2025 and 2026, with charts for the resulting rankings.
- **`Wrapped_vs_My_Formula.ipynb`** puts Spotify’s top-five lists beside the rankings from the proposed formula for both years.

## Proposed-Wrapped scoring

The proposed formula gives songs equal weight to stream count and listening time. Plays lasting at least 15 seconds add to listening time; a play counts as a stream only when it lasts longer than 30 seconds. Each measure is converted to a percentile rank before the two are averaged. This lets an intentional rewind add time without treating it as another stream.

An artist’s score is the average of its five strongest song scores. Artists with fewer than five qualifying songs get zeroes for the missing slots, and songs beyond the top five do not add to the score. This limits how much a long catalog can raise an artist’s result.

Album listening time includes plays lasting at least 15 seconds. An album qualifies when at least seven distinct tracks appear in the history and at least five distinct tracks have a play longer than 30 seconds. Five tracks is the working minimum under the assumption that a typical album has about seven tracks; this gives longer musical soundtracks a fair chance. Qualifying albums receive an even blend of listening-time and tracks-heard percentile ranks.

For the separate minutes comparison, the notebooks add logged time from plays lasting at least 3 seconds. Spotify’s Wrapped total is shown as reported.

## Local data

Personal Spotify exports are excluded from the current Git tree. The notebooks keep their saved charts and tables so readers can see the analysis without access to the underlying export. To run the notebooks locally, place your export under `data/my_spotify_data/Spotify Extended Streaming History/`. The notebooks search for this folder from their current location or a parent folder.

## Reading the comparisons

These notebooks compare logged listening history with Spotify’s reported Wrapped results. Spotify may apply different listening windows, eligibility rules, or ranking methods, so a mismatch is a prompt for investigation rather than proof that Wrapped is wrong.
