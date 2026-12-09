'use client';
import { useRef, useState } from 'react';
import { suggestEmail, providerOf } from '@/lib/email-domains';
import { lp, tr } from '@/lib/i18n';

// The waitlist form: one field, one button. Works without JavaScript too (plain form post to /api/warteliste).
// With JavaScript it stays on the page, catches typos in common providers and says where the e-mail went.
export default function WaitForm({ lang = 'de', source = 'page', id = 'wl-email', note, autoFocus = false }) {
  const t = tr(lang), L = (p) => lp(lang, p);
  const form = useRef(null), field = useRef(null);
  const [email, setEmail] = useState('');
  const [state, setState] = useState('idle');           // idle | sending | sent
  const [err, setErr] = useState('');
  const [sentTo, setSentTo] = useState('');
  const [suggestion, setSuggestion] = useState(null);

  const ERR = {
    email: t('Diese E-Mail-Adresse stimmt so nicht. Prüf sie bitte auf Tippfehler.', 'This e-mail address doesn’t look right. Please check it for typos.'),
    rate: t('Gerade kamen zu viele Anfragen. Versuch es in einer Stunde noch einmal.', 'Too many requests just now. Please try again in an hour.'),
    mail: t('Die Bestätigungs-E-Mail ging nicht raus. Versuch es gleich noch einmal.', 'The confirmation e-mail didn’t go out. Please try again in a moment.'),
    server: t('Das hat nicht geklappt. Versuch es gleich noch einmal.', 'That didn’t work. Please try again in a moment.'),
  };

  async function send(address) {
    setSuggestion(null); setErr(''); setState('sending');
    const body = new FormData(form.current);
    body.set('email', address);
    try {
      const res = await fetch('/api/warteliste', { method: 'POST', body, headers: { Accept: 'application/json' } });
      const data = await res.json().catch(() => ({}));
      if (data.ok) { setSentTo(address); setState('sent'); return; }
      setErr(ERR[data.state] || ERR.server);
    } catch {
      setErr(t('Keine Verbindung. Prüf dein Internet und versuch es noch einmal.', 'No connection. Check your internet and try again.'));
    }
    setState('idle');
  }

  function submit(e) {
    e.preventDefault();
    if (state === 'sending') return;
    const a = email.trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(a)) {
      setErr(t('Gib bitte deine E-Mail-Adresse ein, zum Beispiel name@gmail.com.', 'Please enter your e-mail address, for example name@gmail.com.'));
      field.current?.focus();
      return;
    }
    const s = suggestEmail(a);
    if (s) { setErr(''); setSuggestion(s); return; }
    send(a);
  }

  function again() {
    setState('idle'); setSentTo(''); setEmail('');
    requestAnimationFrame(() => field.current?.focus());
  }

  if (state === 'sent') {
    const p = providerOf(sentTo);
    return (
      <div className="wl-done" role="status">
        <p className="wl-done-h">{t('Fast geschafft.', 'Almost there.')}</p>
        <p>{t('Wir haben dir eine E-Mail an ', 'We sent an e-mail to ')}<b className="addr">{sentTo}</b>{t(' geschickt. Klick auf den Button darin, dann stehst du auf der Warteliste.', '. Click the button in it and you’re on the waitlist.')}</p>
        <p className="fine">
          {p?.spam
            ? (lang === 'en' ? `Nothing there? Check the folder ${p.spamEn}. ` : `Nichts da? Schau im Ordner ${p.spam} nach. `)
            : t('Nichts da? Schau auch im Spam-Ordner nach. ', 'Nothing there? Check your spam folder too. ')}
          <button type="button" className="wl-again" onClick={again}>{t('Andere Adresse eintragen', 'Use another address')}</button>
        </p>
      </div>
    );
  }

  const noteId = id + '-note';
  return (
    <form ref={form} className="wl" action="/api/warteliste" method="post" onSubmit={submit} noValidate>
      <input type="hidden" name="lang" value={lang} />
      <input type="hidden" name="quelle" value={source} />
      <div className="wl-hp" aria-hidden="true"><label>Website <input type="text" name="website" tabIndex={-1} autoComplete="off" /></label></div>
      <label className="sr" htmlFor={id}>{t('E-Mail-Adresse', 'E-mail address')}</label>
      <div className="wl-row">
        <input ref={field} id={id} className="wl-in" type="email" name="email" autoComplete="email" inputMode="email" autoCapitalize="none" spellCheck={false}
          placeholder={t('deine E-Mail-Adresse', 'your e-mail address')} value={email} autoFocus={autoFocus}
          onChange={(e) => { setEmail(e.target.value); if (err) setErr(''); if (suggestion) setSuggestion(null); }}
          aria-invalid={err ? 'true' : undefined} aria-describedby={noteId} required />
        <button className="btn primary" type="submit" disabled={state === 'sending'}>
          {state === 'sending' ? t('Wird gesendet …', 'Sending …') : t('Auf die Warteliste', 'Join the waitlist')}
        </button>
      </div>
      {suggestion && (
        <div className="msg info wl-msg" role="alert">
          {t('Meintest du', 'Did you mean')} <b className="addr">{suggestion}</b>?
          <div className="msg-actions">
            <button type="button" className="btn sm primary" onClick={() => { setEmail(suggestion); send(suggestion); }}>{t('Ja, korrigieren', 'Yes, fix it')}</button>
            <button type="button" className="btn sm" onClick={() => send(email.trim())}>{t('Nein, stimmt so', 'No, it’s correct')}</button>
          </div>
        </div>
      )}
      {err && <div className="msg err wl-msg" role="alert">{err}</div>}
      <p className="fine wl-note" id={noteId}>
        {note || t('Wir schreiben dir nur zum Start, mit deinem Code. Kein Newsletter.', 'We only write to you at launch, with your code. No newsletter.')}
        {' '}<a href={L('/datenschutz')}>{t('Datenschutz', 'Privacy')}</a>
      </p>
    </form>
  );
}
