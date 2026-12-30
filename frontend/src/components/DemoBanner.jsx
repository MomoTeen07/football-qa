import { useEffect, useState } from 'react';
import { api } from '../api/client';

export default function DemoBanner() {
  const [data, setData] = useState(null);
  const [status, setStatus] = useState('loading');

  useEffect(() => {
    const controller = new AbortController();
    api('/api/football/demo', { signal: controller.signal })
      .then((payload) => {
        setData(payload);
        setStatus('success');
      })
      .catch((requestError) => {
        if (requestError.name === 'AbortError') return;
        setStatus('error');
      });
    return () => controller.abort();
  }, []);

  if (status === 'loading') {
    return (
      <section className="demo-panel" aria-label="Démonstration QA">
        <p className="muted">Chargement du panneau de démonstration…</p>
      </section>
    );
  }
  if (status === 'error' || !data) return null;

  return (
    <section className="demo-panel" aria-labelledby="demo-title">
      <div className="demo-head">
        <span className="eyebrow">{data.badge}</span>
        <h2 id="demo-title">{data.title}</h2>
        <p>{data.message}</p>
      </div>
      <ol className="demo-steps">
        {(data.steps || []).map((step) => (
          <li key={step.label}>
            <b>{step.label}</b>
            <span>{step.detail}</span>
          </li>
        ))}
      </ol>
    </section>
  );
}
