import { useState, type FormEvent } from 'react';
import type { Analysis, CategoryComparison, RankedItem } from './types';

const API_URL = import.meta.env.VITE_API_URL ?? 'http://localhost:8000';

function parseLines(value: string) {
  return value.split('\n').map((line) => line.trim()).filter(Boolean);
}

function RankColumn({ title, items }: { title: string; items: RankedItem[] }) {
  return <div className="rank-column"><h3>{title}</h3>{items.length ? items.map((item) => (
    <div className="rank-row" key={`${title}-${item.rank}-${item.label}`}>
      <span className="rank-pill">{item.rank}</span>
      <span className="rank-label">{item.label}</span>
      {item.score != null && <span className="score">{item.score.toFixed(3)}</span>}
    </div>
  )) : <p className="muted">No list supplied</p>}</div>;
}

function CompareSection({ title, data }: { title: string; data: CategoryComparison }) {
  return <section className="result-section">
    <div className="section-title"><span className="eyebrow">COMPARISON</span><h2>{title}</h2></div>
    <div className="rank-board"><RankColumn title="Spotify Wrapped" items={data.wrapped}/><RankColumn title="Proposed-Wrapped" items={data.proposed}/></div>
  </section>;
}

export default function App() {
  const [file, setFile] = useState<File | null>(null);
  const [year, setYear] = useState('2025');
  const [wrappedMinutes, setWrappedMinutes] = useState('');
  const [artists, setArtists] = useState('');
  const [songs, setSongs] = useState('');
  const [albums, setAlbums] = useState('');
  const [result, setResult] = useState<Analysis | null>(null);
  const [error, setError] = useState('');
  const [busy, setBusy] = useState(false);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!file) { setError('Choose your Spotify export ZIP first.'); return; }
    setBusy(true); setError(''); setResult(null);
    const body = new FormData();
    body.append('file', file); body.append('year', year);
    if (wrappedMinutes.trim()) body.append('wrapped_minutes', wrappedMinutes.trim());
    body.append('wrapped_artists', JSON.stringify(parseLines(artists)));
    body.append('wrapped_songs', JSON.stringify(parseLines(songs)));
    body.append('wrapped_albums', JSON.stringify(parseLines(albums)));
    try {
      const response = await fetch(`${API_URL}/api/analyze`, { method: 'POST', body });
      const payload = await response.json();
      if (!response.ok) throw new Error(payload.detail ?? 'Analysis failed.');
      setResult(payload as Analysis);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not reach the analysis API.');
    } finally { setBusy(false); }
  }

  return <main>
    <header className="hero">
      <p className="eyebrow">A LISTENING RECAP, YOUR WAY</p>
      <h1>What did Wrapped see?<br/><em>What else could it say?</em></h1>
      <p className="lede">Compare Spotify’s rankings with Proposed-Wrapped, a transparent formula that balances qualifying plays with listening time.</p>
    </header>

    <section className="steps">
      <div><span>01</span><h2>Request your data</h2><p>Open <a href="https://www.spotify.com/account/privacy/" target="_blank" rel="noreferrer">Spotify Privacy settings</a> and request your extended streaming history. Spotify will email you when the download is ready.</p></div>
      <div><span>02</span><h2>Download the ZIP</h2><p>Download the data export ZIP from Spotify. Keep it zipped; upload the ZIP file below.</p></div>
      <div><span>03</span><h2>Compare the lists</h2><p>Paste the Wrapped top lists you want to compare, then run the analysis.</p></div>
    </section>

    <section className="upload-panel">
      <div className="panel-heading"><div><p className="eyebrow">YOUR DATA</p><h2>Build your comparison</h2></div><span className="privacy-tag">Processed in memory</span></div>
      <form onSubmit={submit}>
        <div className="form-top">
          <label className="field">Wrapped year<select value={year} onChange={(e) => setYear(e.target.value)}><option value="2025">2025</option><option value="2026">2026</option></select></label>
          <label className="field upload-field">Spotify export ZIP<input type="file" accept=".zip,application/zip" onChange={(e) => setFile(e.target.files?.[0] ?? null)}/><small>{file ? file.name : 'Choose the ZIP you downloaded from Spotify'}</small></label>
          <label className="field">Wrapped minutes<input type="number" min="0" value={wrappedMinutes} onChange={(e) => setWrappedMinutes(e.target.value)} placeholder="Optional"/></label>
        </div>
        <div className="wrapped-fields">
          <label className="field">Wrapped top artists<textarea value={artists} onChange={(e) => setArtists(e.target.value)} placeholder={'One per line\nBad Bunny\nOlivia Rodrigo'} rows={5}/></label>
          <label className="field">Wrapped top songs<textarea value={songs} onChange={(e) => setSongs(e.target.value)} placeholder={'One per line\nSong title — Artist'} rows={5}/></label>
          <label className="field">Wrapped top albums<textarea value={albums} onChange={(e) => setAlbums(e.target.value)} placeholder={'One per line\nAlbum title'} rows={5}/></label>
        </div>
        <div className="form-footer"><p>Enter the Wrapped lists in rank order. Paste each list in rank order; the ZIP may not include your Wrapped summary.</p><button disabled={busy}>{busy ? 'Analyzing…' : 'Run comparison'} <span aria-hidden="true">↗</span></button></div>
      </form>
      {error && <p className="error" role="alert">{error}</p>}
    </section>

    {result && <section className="results">
      <div className="results-heading"><p className="eyebrow">YOUR RESULTS · {result.window}</p><h2>Wrapped beside Proposed-Wrapped</h2></div>
      <CompareSection title="Minutes listened" data={result.minutes}/>
      <CompareSection title="Top artists" data={result.artists}/>
      <CompareSection title="Top songs" data={result.songs}/>
      <CompareSection title="Top albums" data={result.albums}/>
      <ul className="notes">{result.notes.map((note) => <li key={note}>{note}</li>)}</ul>
    </section>}
    <footer><span>Spotify Wrapped Compare · Prototype</span><span>Your export stays in this request and is not saved by the API.</span></footer>
  </main>;
}
