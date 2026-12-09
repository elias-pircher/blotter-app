'use client';
import { useEffect, useState } from 'react';
import { lp, tr } from '@/lib/i18n';
import WaitForm from '../WaitForm';

// Opening the link from the confirmation e-mail confirms right away (a POST from the page, so mail scanners
// that only open links don't). Without JavaScript the button below does the same.
export default function Confirm({ token, lang }) {
  const t = tr(lang), L = (p) => lp(lang, p);
  const [state, setState] = useState('idle');           // idle | working | ok | invalid | error
  useEffect(() => {
    let gone = false;
    setState('working');
    const body = new FormData();
    body.set('t', token); body.set('lang', lang);
    fetch('/api/warteliste/bestaetigen', { method: 'POST', body, headers: { Accept: 'application/json' } })
      .then((r) => r.json().catch(() => ({})))
      .then((d) => { if (!gone) setState(d.ok ? 'ok' : d.state === 'ungueltig' ? 'invalid' : 'error'); })
      .catch(() => { if (!gone) setState('error'); });
    return () => { gone = true; };
  }, [token, lang]);

  if (state === 'ok') return (
    <div className="card" role="status">
      <h1>{t('Du stehst auf der Warteliste.', 'You’re on the waitlist.')}</h1>
      <p>{t('Zum Start schicken wir dir einen Code für einen Monat Blotter Pro gratis. Bis dahin bekommst du keine E-Mails von uns.', 'At launch we’ll send you a code for one month of Blotter Pro for free. Until then you won’t get any e-mails from us.')}</p>
      <div className="row-btns"><a className="btn primary" href={L('/')}>{t('Zur Startseite', 'Back to the home page')}</a></div>
      <p className="muted small">{t('Doch nicht? ', 'Changed your mind? ')}<a href={L('/warteliste') + '?abmelden=' + token}>{t('Von der Warteliste austragen', 'Leave the waitlist')}</a></p>
    </div>
  );
  if (state === 'invalid') return (
    <div className="card">
      <h1>{t('Dieser Link gilt nicht mehr.', 'This link no longer works.')}</h1>
      <p>{t('Unbestätigte Einträge löschen wir nach 7 Tagen. Trag dich einfach noch einmal ein.', 'We delete unconfirmed entries after 7 days. Just sign up again.')}</p>
      <WaitForm lang={lang} source="page" />
    </div>
  );
  return (
    <form className="card" method="post" action="/api/warteliste/bestaetigen">
      <h1>{t('Platz auf der Warteliste bestätigen', 'Confirm your place on the waitlist')}</h1>
      <input type="hidden" name="t" value={token} />
      <input type="hidden" name="lang" value={lang} />
      {state === 'error' && <div className="msg err" role="alert">{t('Das hat nicht geklappt. Versuch es noch einmal.', 'That didn’t work. Please try again.')}</div>}
      {state === 'working'
        ? <p role="status"><span className="dot pulse" /> {t('Wird bestätigt …', 'Confirming …')}</p>
        : <button className="btn primary block" type="submit">{t('Bestätigen', 'Confirm')}</button>}
    </form>
  );
}
