import { redirect } from 'next/navigation';
import { Nav, Footer } from '../chrome';
import WaitForm from '../WaitForm';
import Confirm from './Confirm';
import { getLang } from '@/lib/i18n-server';
import { lp, tr } from '@/lib/i18n';
import { waitlistMode } from '@/lib/preview';
import { validToken } from '@/lib/waitlist';

export const dynamic = 'force-dynamic';

const param = (sp, k) => (typeof sp?.[k] === 'string' ? sp[k] : '');

export const generateMetadata = ({ searchParams }) => {
  const en = getLang() === 'en';
  const plain = !param(searchParams, 't') && !param(searchParams, 'abmelden') && !param(searchParams, 's');
  return {
    title: en ? 'Waitlist – Blotter' : 'Warteliste – Blotter',
    description: en ? 'Join the waitlist and get one month of Blotter Pro free at launch.' : 'Trag dich auf die Warteliste ein und bekomm zum Start einen Monat Blotter Pro gratis.',
    ...(plain ? {} : { robots: { index: false, follow: false } }),
  };
};

// /warteliste: the form on its own (a link to share), and every step after it:
// ?s=… the result of a form post without JavaScript, ?t=… the link in the confirmation e-mail, ?abmelden=… leaving the list.
export default function Waitlist({ searchParams }) {
  const lang = getLang(), t = tr(lang), L = (p) => lp(lang, p);
  const token = param(searchParams, 't'), leave = param(searchParams, 'abmelden'), s = param(searchParams, 's');
  let body;

  if (token) {
    body = validToken(token)
      ? <Confirm token={token} lang={lang} />
      : <Card h={t('Dieser Link stimmt nicht.', 'This link isn’t right.')} p={t('Öffne den Link am besten direkt aus der E-Mail. Oder trag dich noch einmal ein.', 'Best open the link straight from the e-mail. Or sign up again.')} form lang={lang} />;
  } else if (leave) {
    body = (
      <form className="card" method="post" action="/api/warteliste/abmelden">
        <h1>{t('Von der Warteliste austragen?', 'Leave the waitlist?')}</h1>
        <p>{t('Wir löschen deine E-Mail-Adresse dann vollständig. Den Code für einen Monat Pro gratis bekommst du dann nicht.', 'We then delete your e-mail address completely. You won’t get the code for one month of Pro free.')}</p>
        <input type="hidden" name="t" value={leave} />
        <input type="hidden" name="lang" value={lang} />
        <button className="btn primary block" type="submit">{t('Austragen', 'Leave the waitlist')}</button>
        <a className="btn block" href={L('/')}>{t('Doch auf der Liste bleiben', 'Stay on the list')}</a>
      </form>
    );
  } else if (s === 'gesendet') {
    body = <Card h={t('Schau in dein Postfach.', 'Check your inbox.')} p={t('Wir haben dir eine E-Mail geschickt. Klick auf den Button darin, dann stehst du auf der Warteliste. Nichts da? Schau auch im Spam-Ordner nach.', 'We sent you an e-mail. Click the button in it and you’re on the waitlist. Nothing there? Check your spam folder too.')} />;
  } else if (s === 'bestaetigt') {
    body = <Card h={t('Du stehst auf der Warteliste.', 'You’re on the waitlist.')} p={t('Zum Start schicken wir dir einen Code für einen Monat Blotter Pro gratis. Bis dahin bekommst du keine E-Mails von uns.', 'At launch we’ll send you a code for one month of Blotter Pro for free. Until then you won’t get any e-mails from us.')} home lang={lang} />;
  } else if (s === 'abgemeldet') {
    body = <Card h={t('Du bist ausgetragen.', 'You’ve left the waitlist.')} p={t('Wir haben deine E-Mail-Adresse gelöscht.', 'We’ve deleted your e-mail address.')} home lang={lang} />;
  } else if (s === 'ungueltig') {
    body = <Card h={t('Dieser Link gilt nicht mehr.', 'This link no longer works.')} p={t('Unbestätigte Einträge löschen wir nach 7 Tagen. Trag dich einfach noch einmal ein.', 'We delete unconfirmed entries after 7 days. Just sign up again.')} form lang={lang} />;
  } else {
    if (!waitlistMode()) redirect(L('/'));
    const err = {
      email: t('Diese E-Mail-Adresse stimmt so nicht. Prüf sie bitte auf Tippfehler.', 'This e-mail address doesn’t look right. Please check it for typos.'),
      rate: t('Gerade kamen zu viele Anfragen. Versuch es in einer Stunde noch einmal.', 'Too many requests just now. Please try again in an hour.'),
      mail: t('Die Bestätigungs-E-Mail ging nicht raus. Versuch es gleich noch einmal.', 'The confirmation e-mail didn’t go out. Please try again in a moment.'),
      server: t('Das hat nicht geklappt. Versuch es gleich noch einmal.', 'That didn’t work. Please try again in a moment.'),
    }[s];
    body = (
      <div className="card wide">
        <span className="eyebrow">{t('Blotter startet bald', 'Blotter launches soon')}</span>
        <h1>{t('Einen Monat Pro gratis, zum Start.', 'One month of Pro free, at launch.')}</h1>
        <p>{t('Trag dich auf die Warteliste ein. Wenn Blotter startet, bekommst du per E-Mail einen Code für einen Monat Blotter Pro: Journal, Backtesting und Demo-Prop-Konten.', 'Join the waitlist. When Blotter launches, you’ll get a code by e-mail for one month of Blotter Pro: journal, backtesting and demo prop accounts.')}</p>
        {err && <div className="msg err" role="alert">{err}</div>}
        <WaitForm lang={lang} source="page" />
        <p className="muted small"><a href={L('/')}>{t('Was ist Blotter?', 'What is Blotter?')}</a></p>
      </div>
    );
  }

  return (
    <>
      <Nav />
      <main className="wrap center">{body}</main>
      <Footer />
    </>
  );
}

function Card({ h, p, form, home, lang }) {
  const t = tr(lang || 'de');
  return (
    <div className="card" role={form ? undefined : 'status'}>
      <h1>{h}</h1>
      <p>{p}</p>
      {form && <WaitForm lang={lang} source="page" />}
      {home && <div className="row-btns"><a className="btn primary" href={lp(lang, '/')}>{t('Zur Startseite', 'Back to the home page')}</a></div>}
    </div>
  );
}
