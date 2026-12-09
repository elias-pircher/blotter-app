import { getLang, getPath } from '@/lib/i18n-server';
import { lp, tr } from '@/lib/i18n';
import { waitlistMode } from '@/lib/preview';

// the mark: three candles stepping up, the same drawing as the journal and the app icon
export function Logo({ size = 26 }) {
  return (
    <svg viewBox="0 0 28 28" width={size} height={size} aria-hidden="true">
      <path d="M6 15v9" stroke="#447794" strokeWidth="1.6" strokeLinecap="round" />
      <path d="M14 9v14" stroke="#7FA9C4" strokeWidth="1.6" strokeLinecap="round" />
      <path d="M22 2v15" stroke="#CFE1EE" strokeWidth="1.6" strokeLinecap="round" />
      <rect x="3.5" y="17" width="5" height="5" rx="1" fill="#447794" />
      <rect x="11.5" y="11" width="5" height="8" rx="1" fill="#7FA9C4" />
      <rect x="19.5" y="4" width="5" height="10" rx="1" fill="#CFE1EE" />
    </svg>
  );
}

// the link that opens this page in the other language
export const switchHref = (to, path) => `/api/lang?to=${to}&next=${encodeURIComponent(path)}`;

export function Nav({ loggedIn }) {
  const lang = getLang(), t = tr(lang), L = (p) => lp(lang, p), other = lang === 'en' ? 'de' : 'en';
  return (
    <header className="nav">
      <div className="wrap">
        <a className="logo" href={L('/')} aria-label="Blotter"><Logo />Blotter</a>
        <nav className="links" aria-label={t('Seiten', 'Pages')}>
          <a href={L('/#journal')}>Journal</a>
          <a href={L('/#backtesting')}>Backtesting</a>
          <a href={L('/#prop')}>{t('Prop-Konten', 'Prop accounts')}</a>
          <a href={L('/#preis')}>{t('Preise', 'Pricing')}</a>
          <a href={L('/#fragen')}>{t('Fragen', 'FAQ')}</a>
        </nav>
        <span className="sp" />
        <a className="link lang-sw" href={switchHref(other, getPath())} hrefLang={other} lang={other}
          aria-label={other === 'en' ? 'English version' : 'Deutsche Version'} title={other === 'en' ? 'English' : 'Deutsch'}>{other.toUpperCase()}</a>
        {loggedIn
          ? <a className="btn sm primary" href="/app">{t('Zum Journal', 'Open journal')}</a>
          : waitlistMode()
            // before launch: no sign-in for the public, the one action is the waitlist
            ? <a className="btn sm primary" href={L('/#warteliste')}>{t(<><span className="cta-l">Auf die Warteliste</span><span className="cta-s">Warteliste</span></>, <><span className="cta-l">Join the waitlist</span><span className="cta-s">Waitlist</span></>)}</a>
            : <><a className="link hide-xs" href={L('/login')}>{t('Anmelden', 'Log in')}</a><a className="btn sm primary" href={L('/login') + '?next=' + L('/abo')}>{t(<><span className="cta-l">Kostenlos testen</span><span className="cta-s">Gratis testen</span></>, 'Try it free')}</a></>}
      </div>
    </header>
  );
}

export function Footer() {
  const lang = getLang(), t = tr(lang), L = (p) => lp(lang, p), path = getPath();
  return (
    <footer className="foot">
      <div className="wrap">
        <div className="f-brand">
          <a className="logo" href={L('/')} aria-label="Blotter"><Logo size={24} />Blotter</a>
          <p>{t('Das Trading Journal, das misst, ob du deinem System folgst.', 'The trading journal that measures whether you follow your system.')}</p>
        </div>
        <nav aria-label={t('Rechtliches', 'Legal')}>
          <a href={L('/impressum')}>{t('Impressum', 'Legal notice')}</a>
          <a href={L('/datenschutz')}>{t('Datenschutz', 'Privacy')}</a>
          <a href={L('/agb')}>{t('AGB', 'Terms')}</a>
          {waitlistMode()
            ? <a href={L('/warteliste')}>{t('Warteliste', 'Waitlist')}</a>
            : <a href={L('/login')}>{t('Anmelden', 'Log in')}</a>}
        </nav>
        <div className="f-base">
          <span>© {new Date().getFullYear()} Blotter</span>
          <span className="foot-lang" aria-label={t('Sprache', 'Language')}>
            {lang === 'de' ? <b>Deutsch</b> : <a href={switchHref('de', path)} hrefLang="de" lang="de">Deutsch</a>}
            {lang === 'en' ? <b>English</b> : <a href={switchHref('en', path)} hrefLang="en" lang="en">English</a>}
          </span>
        </div>
      </div>
    </footer>
  );
}
