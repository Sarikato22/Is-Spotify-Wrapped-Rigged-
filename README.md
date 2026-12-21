# Spotify Wrapped vs. listening history

This project explores how Spotify Wrapped compares with the listening history in the Spotify data export.

## Notebooks

- **`Spotify_Wrapped_2025_Comparison.ipynb`** compares the 2025 Wrapped summary with the 2025 extended streaming history. It looks at listening minutes and the top artists, songs, and albums. Charts put Wrapped’s ordered top five next to rankings calculated from the exported history.
- **`Suggested_Wrapped_Formula.ipynb`** tests a proposed hybrid song score based on stream-count and listening-time percentiles, plus a separate album score that balances track plays and breadth.
- **`Spotify_Analysis_2026.ipynb`** compares the 2026 listening history through **November 15, 2026** with the 2026 Wrapped figures supplied manually by the account owner. It uses the same chart style as the 2025 notebook.

## 2026 Wrapped data

The 2026 Wrapped summary was not present in the Spotify export we received. The 2026 notebook therefore uses the top artists, songs, albums, and 10,126 minutes that the account owner provided manually. The export’s 2026 streaming history is used for the independent history-based calculations. The supplied Wrapped lists do not include per-item play counts, so the charts compare their ranks with history listening time rather than comparing Wrapped and history counts directly.

## Interpretation notes

The notebooks calculate rankings from logged milliseconds played. Spotify Wrapped may use different listening windows, eligibility rules, or ranking methods, so differences are descriptive and do not by themselves establish an error in Wrapped. For 2026, the history window is January 1 through November 15 inclusive, using the `America/Denver` timezone.
