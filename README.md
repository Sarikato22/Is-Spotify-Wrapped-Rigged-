# Spotify Wrapped: What Does Your Listening History Say?
 
Every year Wrapped tells you your top songs, artists, and albums. But how does that compare to what's actually in your listening history?
 
This project puts the two side by side. It also tries out a different, fully transparent ranking method called **Proposed-Wrapped**, so you can see exactly why something made your top five.
 
> **Heads up:** this isn't a recreation of Spotify's ranking system, which is unpublished. It's an exploration.
 
## What's inside
 
Each notebook runs on its own, so start wherever you're curious.
 
| Notebook | What it answers |
| --- | --- |
| `Spotify_Wrapped_2025.ipynb` | How do my 2025 Wrapped minutes, artists, songs, and albums compare to my streaming history? |
| `Spotify_Analysis_2026.ipynb` | Same question for 2026, with Wrapped results entered by hand |
| `Suggested_Wrapped_Formula.ipynb` | What would my top songs, artists, and albums be under Proposed-Wrapped? (with charts) |
| `Wrapped_vs_My_Formula.ipynb` | How do Spotify's top fives stack up against Proposed-Wrapped for both years? |
 
## Run it with your own data
 
### 1. Get your Spotify data
 
Go to your Spotify account's privacy settings and request your data. You'll want:
 
- **Extended streaming history** (required)
- **Account data** (needed for the 2025 Wrapped file)
 
Spotify can take a while to send it, up to about 30 days for the extended history.
 
### 2. Clone the repo and install the tools
 
You'll need Python installed.
 
```bash
git clone <repo-url>
cd <repo-folder>
pip install jupyter pandas matplotlib
```
 
### 3. Add your files
 
Unzip your export and arrange it like this inside the project:
 
```text
data/
└── my_spotify_data/
    ├── Spotify Extended Streaming History/
    └── Spotify Account Data/
        └── Wrapped2025.json
```
 
Your export is personal, so keep it private. The `data/` folder is already ignored by Git.
 
### 4. Open a notebook
 
```bash
jupyter notebook
```
 
Pick a notebook and run the cells from top to bottom.
 
**For 2026:** the export used here didn't include a `Wrapped2026.json`, so the Wrapped values are typed into the notebook. Swap in your own before you compare.
 
## How Proposed-Wrapped ranks things
 
### Songs: how often *and* how long
 
- A play of at least 15 seconds adds listening time.
- A play longer than 30 seconds also counts as a stream.
 
Your score is the average of the song's stream-count percentile and listening-time percentile, weighted equally. Replaying your favorite section can add time without adding a stream.
 
### Artists: your five strongest songs
 
An artist's score is the average of their five highest song scores. Fewer than five? The empty spots count as zero. Anything past the top five doesn't count, so a huge catalog isn't as much of an advantage.
 
### Albums: did you really listen to it?
 
To qualify, an album needs:
 
- at least **7 different tracks** in your history, and
- at least **5 different tracks** with a play longer than 30 seconds.
 
The five-track minimum assumes a typical album has about seven tracks, while still giving long musical soundtracks a fair chance. Qualified albums are scored on an even blend of percentile ranks for listening time (plays of 15+ seconds) and tracks heard.
 
### Total minutes
 
This comparison is separate. The notebooks add up time from plays of at least 3 seconds and show it next to Spotify's reported total.
 
## Before you read too much into the differences
 
Timestamps are converted to `America/Denver` time and filtered to January 1 through November 15. If you live somewhere else, you may want to change the time zone.
 
Spotify may use different dates, eligibility rules, or ranking methods. A mismatch is something fun to dig into, but it doesn't mean Wrapped is wrong.
 
## Coming soon: web app
 
I'm building a React and FastAPI app where you can upload your export and compare your Wrapped with Proposed-Wrapped, no notebooks needed. I'll add the link here when it's ready.
 