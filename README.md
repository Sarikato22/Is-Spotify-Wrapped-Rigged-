 # Spotify Wrapped vs. listening history

This project explores how Spotify Wrapped compares with the listening history in the Spotify data export.

## Notebooks

- **`Spotify_Wrapped_2025.ipynb`** compares the 2025 Wrapped summary with the 2025 extended streaming history. It looks at listening minutes and the top artists, songs, and albums. Charts put Wrapped’s ordered top five next to rankings calculated from the exported history.
- **`Wrapped_vs_My_Formula.ipynb`** puts Spotify’s Wrapped lists beside your proposed versions for 2025 and 2026.
- **`Suggested_Wrapped_Formula.ipynb`** tests proposed song, artist, and album scores. Artist scores average the five strongest song scores, with missing slots counted as zero.
- **`Spotify_Analysis_2026.ipynb`** compares the 2026 listening history through **November 15, 2026** with the 2026 Wrapped figures supplied manually by the account owner. It uses the same chart style as the 2025 notebook.

## 2026 Wrapped data

The 2026 Wrapped summary was not present in the Spotify export we received. The 2026 notebook therefore uses the top artists, songs, albums, and 10,126 minutes that the account owner provided manually. The export’s 2026 streaming history is used for the independent history-based calculations. The supplied Wrapped lists do not include per-item play counts, so the charts compare Wrapped rank with history stream counts for artists and songs, and listening time for minutes and albums.

## Interpretation notes

Our version adds listening time from plays lasting at least 3 seconds, which leaves out very brief taps while you skip songs. In Proposed-Wrapped, plays lasting at least 15 seconds add time, while a play must last longer than 30 seconds to count as a stream. We score songs half by streams and half by listening time. An artist’s score averages its five strongest song scores; missing slots count as zero and songs beyond five do not add to the score. This limits the advantage of a long catalog while letting an intentional rewind add time without treating it as another stream. Spotify's supplied Wrapped values remain as reported.

For albums, album listening time from plays lasting at least 15 seconds. To qualify, an album needs at least 7 different tracks in your history and at least 5 different tracks with a play longer than 30 seconds. We chose five because we assume a typical album has about seven tracks, which gives musicals with longer tracklists a fair chance. Qualifying albums are ranked using an even mix of listening time and the number of tracks heard.

The notebooks calculate rankings from logged milliseconds played. Spotify Wrapped may use different listening windows, eligibility rules, or ranking methods, so differences are descriptive and do not by themselves establish an error in Wrapped. For 2026, the history window is January 1 through November 15 inclusive, using the `America/Denver` timezone.
