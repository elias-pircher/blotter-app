import { createClient } from '@/lib/supabase/server';
import { isActive, hadSubscription } from '@/lib/stripe';
import { TRIAL_DAYS } from '@/lib/plans';
import { Nav, Footer } from './chrome';
import { getLang } from '@/lib/i18n-server';
import { lp } from '@/lib/i18n';
import { Scenes, Replay } from './motion';
import { Instrument } from './instrument';
import WaitForm from './WaitForm';
import { waitlistMode } from '@/lib/preview';
import './landing.css';

export const dynamic = 'force-dynamic';

// all words of the page, German and English
const COPY = {
  de: {
    h1a: 'Miss deine Disziplin.', h1b: 'Nicht deinen Kontostand.',
    lead: 'Blotter hält fest, wie jeder Trade endet: Take Profit, Break Even oder Stop Loss. Dazu Kalender, Learnings, Outlooks, Backtesting und Demo-Prop-Konten.',
    how: 'So funktioniert Blotter',
    fineTrial: 'Danach ab 7,99 € im Monat. Monatlich kündbar.', fineNew: (d) => `Neu bei Blotter: ${d} Tage kostenlos, danach ab 7,99 € im Monat.`,
    toJournal: 'Zum Journal', tryDays: (d) => `${d} Tage kostenlos testen`, choosePlan: 'Abo wählen',

    threeH: 'Jeder Trade endet auf eine von drei Arten.',
    outcomes: [
      ['TP', 'Take Profit', 'Wie geplant ins Ziel. Gezählt wird, dass der Plan aufging, nicht wie viel.'],
      ['BE', 'Break Even', 'Stop auf Einstieg gezogen, kein Verlust. Disziplin, die man oft vergisst.'],
      ['SL', 'Stop Loss', 'Der Stop griff, so wie geplant. Auch das ist ein sauberer Trade.'],
    ],
    creedA: 'Blotter zählt nicht, wie viel du verdient hast.', creedB: 'Sondern ob du deinem System gefolgt bist.',

    jH: 'Dein Trading, Tag für Tag.',
    steps: [
      ['Der Monat auf einen Blick', 'Jeder Tag zeigt, wie deine Trades endeten. Darüber deine Win-Rate, neben jeder Woche ihre Bilanz. Ein Filter zeigt nur, was zu einem Konto gehört.'],
      ['Der Chart gehört zum Trade', 'Jeder Eintrag mit Screenshot, Setup, Notiz und Ergebnis. Screenshots fügst du mit ⌘V direkt aus der Zwischenablage ein.'],
      ['Was du gelernt hast', 'Learnings als Timeline, mit Kategorien und Suche. So machst du denselben Fehler nicht zweimal.'],
      ['Der Plan vor der Session', 'Outlooks mit HTF- und LTF-Bias, bevor du handelst. Danach der Abgleich: eingetreten oder nicht.'],
    ],
    shotAlt: ['Kalender im Journal mit Win-Rate und Wochenbilanz', 'Ein Handelstag mit Trade, Screenshot und Notiz', 'Learnings als Timeline', 'Outlooks mit Bias und Abgleich'],

    btH: 'Teste dein Setup, bevor es Geld kostet.',
    btSub: 'Spiel den Markt Kerze für Kerze nach. Du setzt Entry, Stop und Ziel, Blotter rechnet jeden Trade in R und führt die Statistik der Session.',
    spec: [['6', 'Märkte', 'Nasdaq 100, S&P 500, DAX 40, Gold, EUR/USD, GBP/USD'], ['10', 'Zeiteinheiten', 'Von 1 Minute bis Monthly, gewechselt mit einem Klick'], ['R', 'pro Trade', 'Entry, Stop und Ziel gesetzt, das Ergebnis in R. Dazu Win-Rate und Equity-Kurve der Session.']],
    btPlan: (d) => <>Im Abo <b>Journal + Backtesting</b>, 14,99 € im Monat. Die ersten {d} Tage sind kostenlos.</>,
    btTry: 'Backtesting kostenlos testen', btStart: 'Mit Backtesting starten',

    proKicker: 'In Pro', proH: 'Backteste wie auf deinem Prop-Konto.',
    proSub: 'Wähl ein Futures- oder CFD-Konto in deiner Größe. Blotter rechnet jeden Trade in Dollar, mit deinen Lots oder Kontrakten, und prüft die Regeln deiner Prop-Firma Minute für Minute.',
    demo: 'Demo-Konten fürs Backtesting. Kein echtes Geld, keine echten Orders.',
    propPoints: [
      ['Futures', '25K bis 150K. NQ, ES, Gold, Euro und Pfund in ganzen Kontrakten, als Mini oder Micro.'],
      ['CFD', '10K bis 100K. Lots ab 0,01, Bid und Ask, Spread, Kommission und Margin.'],
      ['Regeln', 'Gewinnziel, Tagesverlust und maximaler Verlust, statisch oder trailing. Am Limit schließt Blotter die Position.'],
      ['Größe nach Risiko', 'Sag, wie viel du riskieren willst. Blotter rechnet Lots oder Kontrakte aus deinem Stop.'],
    ],
    mt: { sellP: ['1,08', '42'], buyP: ['1,08', '43'], lots: '0,50', risk: 'Risiko', riskV: '−102,50 $', ofAcct: 'vom Konto', ofAcctV: '0,21 %', margin: 'Margin', marginV: '542,16 $' },
    fuActive: 'Aktiv', fuBal: '51.240,00 $', meters: [['Gewinnziel', '+1.240 $ von 3.000 $', 41, 'tp'], ['Tagesverlust', '−150 $ von 1.200 $', 12.5, 'sl'], ['Max. Verlust', 'Grenze 49.240 $', 0, 'sl']],
    proPlan: (d) => <>Im Abo <b>Pro</b>, 22,99 € im Monat. Die ersten {d} Tage sind kostenlos.</>,
    proTry: 'Pro kostenlos testen', proStart: 'Mit Pro starten',

    moreH: 'Und alles, was ein Journal braucht.',
    more: [
      ['Bis zu 10 Konten', 'Live, Funded, Demo. Ein Filter zeigt nur, was zu einem Konto gehört.'],
      ['Auf jedem Gerät', 'Im Browser auf Mac, Windows, iPhone und Android. Deine Einträge sind überall gleich.'],
      ['15 Farbschemen', 'Dunkel oder hell, von Tiefsee bis Sand. Das Journal sieht aus, wie du arbeitest.'],
      ['Screenshots mit ⌘V', 'Direkt aus der Zwischenablage an den Eintrag, ohne Umweg über Dateien.'],
      ['Wochenbilanz', 'Neben jeder Woche ihre Bilanz aus TP, BE und SL, darüber die Win-Rate des Monats.'],
      ['Nur für dich', 'Jedes Konto hat einen eigenen, getrennten Datenbereich. Screenshots liegen privat.'],
    ],

    priceH: 'Drei Abos. Jederzeit wechselbar.',
    priceSub: (d) => `Die ersten ${d} Tage sind kostenlos, danach gelten diese Endpreise. Monatlich kündbar.`,
    perMonth: 'im Monat', incl: 'Enthalten', then: (d, a) => `${d} Tage kostenlos, danach ${a} im Monat.`, journalStart: 'Mit dem Journal starten', plansLabel: 'Abo auswählen',
    tiers: [
      { id: 'journal', name: 'Journal', amt: '7,99 €', lead: 'Deine Live-Trades festhalten und auswerten.',
        list: ['Unbegrenzt Trades, Learnings und Outlooks', 'Kalender mit Win-Rate und Wochenbilanz', 'Screenshots zu jedem Eintrag', 'Bis zu 10 Konten, alle Geräte synchron', '15 Farbschemen, dunkel oder hell'] },
      { id: 'backtest', name: 'Journal + Backtesting', amt: '14,99 €', lead: 'Dazu der Markt zum Nachspielen.',
        list: ['Das komplette Journal', 'Backtesting Kerze für Kerze, von 1 Minute bis Monthly', 'Sechs Märkte mit deinen eigenen Kursdaten', 'Zeichenwerkzeuge, jeder Trade in R', 'Statistik und Equity-Kurve pro Session'] },
      { id: 'pro', name: 'Pro', amt: '22,99 €', lead: 'Dazu Demo-Prop-Konten für Futures und CFDs.',
        list: ['Alles aus Journal + Backtesting', 'Futures-Konten von 25K bis 150K, in Kontrakten', 'CFD-Konten von 10K bis 100K, in Lots ab 0,01', 'Gewinnziel, Tagesverlust und Max. Verlust', 'Kontostand und Statistik in Dollar'] },
    ],

    faqH: 'Gut zu wissen', faqSub: 'Die Fragen, die vor dem Start am häufigsten kommen.',
    faq: (days) => [
      ['Wer sieht meine Trades?', 'Nur du. Jedes Konto hat einen eigenen, getrennten Datenbereich, und Screenshots liegen in einem privaten Speicher.'],
      ['Geht es um meinen Kontostand?', 'Im Journal nicht. Blotter hält fest, ob ein Trade im Take Profit, im Stop Loss oder auf Break Even endete. So misst du, wie gut du deinem System folgst, und nicht deine Tagesform. Nur auf den Prop-Konten im Backtesting rechnest du in Dollar, weil dort die Regeln der Prop-Firma zählen.'],
      ['Wie funktioniert der kostenlose Test?', `Du wählst ein Abo und hinterlegst bei Stripe eine Zahlungsmethode. Die ersten ${days} Tage hast du vollen Zugang, und es wird nichts abgebucht. Danach läuft dein Abo zum Monatspreis weiter. Kündigst du vorher, zahlst du nichts. Den Test gibt es einmal pro Konto.`],
      ['Welches Abo passt zu mir?', 'Wenn du deine Live-Trades festhalten und auswerten willst, reicht das Journal. Willst du dein Setup vorher auf vergangenen Kursen testen, nimm Journal + Backtesting. Tradest du bei einer Prop-Firma, nimm Pro: Dann backtestest du auf einem Konto mit deiner Kontogröße, deinen Lots oder Kontrakten und den Regeln der Firma. Das Journal ist in allen drei Abos gleich.'],
      ['Was sind Prop-Konten?', 'Demo-Konten fürs Backtesting, enthalten in Pro. Futures-Konten mit 25K, 50K, 100K oder 150K handeln ganze Kontrakte, CFD-Konten mit 10K, 25K, 50K oder 100K handeln Lots ab 0,01. Blotter rechnet Spread, Kommission und Margin, prüft Gewinnziel, Tagesverlust und maximalen Verlust und schließt die Position am Limit, wie es die Firma tun würde. Es ist eine Simulation: Es werden keine echten Orders ausgeführt.'],
      ['Kann ich später wechseln?', 'Ja, jederzeit unter Einstellungen im Journal. Während des kostenlosen Tests kostet ein Wechsel nichts. Danach gilt: Beim Wechsel zu einem größeren Abo zahlst du nur die Differenz für die restlichen Tage des Monats. Wechselst du zurück, wird der nicht genutzte Teil mit deiner nächsten Rechnung verrechnet, und deine Backtests und Konten bleiben gespeichert.'],
      ['Woher kommen die Kursdaten fürs Backtesting?', 'Du lädst 1-Minuten-Daten einmal selbst herunter, zum Beispiel kostenlos bei HistData, und importierst sie in Blotter. Eine Schritt-für-Schritt-Anleitung steht direkt auf der Backtesting-Seite. Danach liegen die Daten privat in deinem Konto.'],
      ['Brauche ich eine App?', 'Nein. Blotter läuft im Browser auf Mac, Windows, iPhone und Android. Deine Einträge sind auf allen Geräten gleich.'],
      ['Wie kündige ich?', 'Im Journal unter Einstellungen → „Abo verwalten oder kündigen“. Das Abo läuft dann bis zum Ende des bezahlten Monats. Kündigst du während des Tests, endet dein Zugang mit dem letzten Testtag und es wird nichts abgebucht.'],
    ],

    endH: 'Halte dich an das System.',
    endFineTrial: 'Danach ab 7,99 € im Monat. Kündigst du im Test, zahlst du nichts.', endFineNew: (d) => `Neu bei Blotter: ${d} Tage kostenlos, danach ab 7,99 € im Monat.`,

    // before launch: the waitlist instead of sign-up and checkout
    wl: {
      heroNote: 'Blotter startet bald. Zum Start bekommst du einen Code für einen Monat Pro gratis. Kein Newsletter.',
      join: 'Auf die Warteliste',
      proPlan: <>Im Abo <b>Pro</b>, 22,99 € im Monat. Über die Warteliste bekommst du zum Start einen Monat gratis.</>,
      priceSub: 'Diese Endpreise gelten ab dem Start, monatlich kündbar. Wer auf der Warteliste steht, bekommt einen Monat Pro gratis.',
      tierFine: (t) => (t.id === 'pro' ? 'Mit dem Code von der Warteliste ist der erste Monat gratis.' : `${t.amt} im Monat ab dem Start.`),
      faq: [
        ['Wann startet Blotter?', 'Bald. Das Journal ist in der letzten Testphase. Wer auf der Warteliste steht, erfährt es als Erstes, per E-Mail.'],
        ['Was bekomme ich über die Warteliste?', 'Zum Start einen persönlichen Code für einen Monat Blotter Pro gratis: Journal, Backtesting und Demo-Prop-Konten. Wir schreiben dir nur zum Start, kein Newsletter. Austragen kannst du dich jederzeit über den Link in unseren E-Mails.'],
      ],
      endLede: 'Blotter startet bald. Trag dich ein, dann bekommst du zum Start einen Code für einen Monat Blotter Pro gratis.',
    },
  },
  en: {
    h1a: 'Measure your discipline.', h1b: 'Not your account balance.',
    lead: 'Blotter records how every trade ends: take profit, break even or stop loss. With a calendar, learnings, outlooks, backtesting and demo prop accounts.',
    how: 'How Blotter works',
    fineTrial: 'Then from €7.99 a month. Cancel monthly.', fineNew: (d) => `New to Blotter: ${d} days free, then from €7.99 a month.`,
    toJournal: 'Open journal', tryDays: (d) => `Try ${d} days free`, choosePlan: 'Choose a plan',

    threeH: 'Every trade ends in one of three ways.',
    outcomes: [
      ['TP', 'Take profit', 'Into the target, as planned. What counts is that the plan worked, not how much it made.'],
      ['BE', 'Break even', 'Stop moved to entry, no loss. The discipline people tend to forget.'],
      ['SL', 'Stop loss', 'The stop did its job, as planned. That is a clean trade too.'],
    ],
    creedA: 'Blotter doesn’t count how much you made.', creedB: 'It counts whether you followed your system.',

    jH: 'Your trading, day by day.',
    steps: [
      ['The month at a glance', 'Every day shows how your trades ended. Above it your win rate, next to each week its summary. A filter shows only what belongs to one account.'],
      ['The chart belongs to the trade', 'Every entry with screenshot, setup, note and outcome. Paste screenshots straight from the clipboard with ⌘V.'],
      ['What you learned', 'Learnings as a timeline, with categories and search. So you don’t make the same mistake twice.'],
      ['The plan before the session', 'Outlooks with HTF and LTF bias before you trade. Afterwards the check: did it play out or not.'],
    ],
    shotAlt: ['The journal calendar with win rate and weekly summary', 'A trading day with trade, screenshot and note', 'Learnings as a timeline', 'Outlooks with bias and check'],

    btH: 'Test your setup before it costs money.',
    btSub: 'Replay the market candle by candle. You set entry, stop and target, Blotter counts every trade in R and keeps the session’s stats.',
    spec: [['6', 'markets', 'Nasdaq 100, S&P 500, DAX 40, gold, EUR/USD, GBP/USD'], ['10', 'timeframes', 'From 1 minute to monthly, switched with one click'], ['R', 'per trade', 'Entry, stop and target set, the result in R. Plus the session’s win rate and equity curve.']],
    btPlan: (d) => <>In the <b>Journal + Backtesting</b> plan, €14.99 a month. The first {d} days are free.</>,
    btTry: 'Try backtesting free', btStart: 'Start with backtesting',

    proKicker: 'In Pro', proH: 'Backtest as if on your prop account.',
    proSub: 'Pick a futures or CFD account in your size. Blotter counts every trade in dollars, with your lots or contracts, and checks your prop firm’s rules minute by minute.',
    demo: 'Demo accounts for backtesting. No real money, no real orders.',
    propPoints: [
      ['Futures', '25K to 150K. NQ, ES, gold, euro and pound in whole contracts, as mini or micro.'],
      ['CFD', '10K to 100K. Lots from 0.01, bid and ask, spread, commission and margin.'],
      ['Rules', 'Profit target, daily loss and max loss, static or trailing. At the limit Blotter closes the position.'],
      ['Size by risk', 'Say how much you want to risk. Blotter works out lots or contracts from your stop.'],
    ],
    mt: { sellP: ['1.08', '42'], buyP: ['1.08', '43'], lots: '0.50', risk: 'Risk', riskV: '−$102.50', ofAcct: 'of account', ofAcctV: '0.21%', margin: 'Margin', marginV: '$542.16' },
    fuActive: 'Active', fuBal: '$51,240.00', meters: [['Profit target', '+$1,240 of $3,000', 41, 'tp'], ['Daily loss', '−$150 of $1,200', 12.5, 'sl'], ['Max loss', 'Limit $49,240', 0, 'sl']],
    proPlan: (d) => <>In the <b>Pro</b> plan, €22.99 a month. The first {d} days are free.</>,
    proTry: 'Try Pro free', proStart: 'Start with Pro',

    moreH: 'And everything a journal needs.',
    more: [
      ['Up to 10 accounts', 'Live, funded, demo. A filter shows only what belongs to one account.'],
      ['On every device', 'In the browser on Mac, Windows, iPhone and Android. Your entries are the same everywhere.'],
      ['15 colour themes', 'Dark or light, from Deep sea to Sand. The journal looks the way you work.'],
      ['Screenshots with ⌘V', 'Straight from the clipboard onto the entry, no detour through files.'],
      ['Weekly summary', 'Next to each week its summary of TP, BE and SL, above it the month’s win rate.'],
      ['Only for you', 'Every account has its own separate data area. Screenshots are stored privately.'],
    ],

    priceH: 'Three plans. Switch any time.',
    priceSub: (d) => `The first ${d} days are free, after that these final prices apply. Cancel monthly.`,
    perMonth: 'a month', incl: 'Included', then: (d, a) => `${d} days free, then ${a} a month.`, journalStart: 'Start with the journal', plansLabel: 'Choose a plan',
    tiers: [
      { id: 'journal', name: 'Journal', amt: '€7.99', lead: 'Record and review your live trades.',
        list: ['Unlimited trades, learnings and outlooks', 'Calendar with win rate and weekly summary', 'Screenshots on every entry', 'Up to 10 accounts, all devices in sync', '15 colour themes, dark or light'] },
      { id: 'backtest', name: 'Journal + Backtesting', amt: '€14.99', lead: 'Plus the market to replay.',
        list: ['The complete journal', 'Candle-by-candle backtesting, from 1 minute to monthly', 'Six markets with your own price data', 'Drawing tools, every trade in R', 'Stats and equity curve per session'] },
      { id: 'pro', name: 'Pro', amt: '€22.99', lead: 'Plus demo prop accounts for futures and CFDs.',
        list: ['Everything in Journal + Backtesting', 'Futures accounts from 25K to 150K, in contracts', 'CFD accounts from 10K to 100K, in lots from 0.01', 'Profit target, daily loss and max loss', 'Balance and stats in dollars'] },
    ],

    faqH: 'Good to know', faqSub: 'The questions people ask most before they start.',
    faq: (days) => [
      ['Who can see my trades?', 'Only you. Every account has its own separate data area, and screenshots are kept in private storage.'],
      ['Is it about my account balance?', 'Not in the journal. Blotter records whether a trade ended at take profit, stop loss or break even. That way you measure how well you follow your system, not how your day went. Only on the prop accounts in backtesting do you count in dollars, because that is where the prop firm’s rules apply.'],
      ['How does the free trial work?', `You pick a plan and add a payment method with Stripe. For the first ${days} days you have full access and nothing is charged. After that your plan continues at the monthly price. Cancel before then and you pay nothing. The trial is available once per account.`],
      ['Which plan is right for me?', 'If you want to record and review your live trades, the journal is enough. If you want to test your setup on past prices first, take Journal + Backtesting. If you trade with a prop firm, take Pro: you backtest on an account with your account size, your lots or contracts and the firm’s rules. The journal is the same in all three plans.'],
      ['What are prop accounts?', 'Demo accounts for backtesting, included in Pro. Futures accounts with 25K, 50K, 100K or 150K trade whole contracts, CFD accounts with 10K, 25K, 50K or 100K trade lots from 0.01. Blotter calculates spread, commission and margin, checks the profit target, daily loss and max loss, and closes the position at the limit, just as the firm would. It is a simulation: no real orders are placed.'],
      ['Can I switch later?', 'Yes, at any time under Settings in the journal. During the free trial a switch costs nothing. After that, when you move to a bigger plan you only pay the difference for the rest of the month. If you move back, the unused part is credited on your next invoice, and your backtests and accounts stay saved.'],
      ['Where does the price data for backtesting come from?', 'You download 1-minute data once yourself, for example for free from HistData, and import it into Blotter. A step-by-step guide is right on the backtesting page. After that the data sits privately in your account.'],
      ['Do I need an app?', 'No. Blotter runs in the browser on Mac, Windows, iPhone and Android. Your entries are the same on every device.'],
      ['How do I cancel?', 'In the journal under Settings → “Manage or cancel plan”. Your plan then runs until the end of the paid month. If you cancel during the trial, your access ends with the last trial day and nothing is charged.'],
    ],

    endH: 'Stick to the system.',
    endFineTrial: 'Then from €7.99 a month. Cancel during the trial and you pay nothing.', endFineNew: (d) => `New to Blotter: ${d} days free, then from €7.99 a month.`,

    wl: {
      heroNote: 'Blotter launches soon. At launch you get a code for one month of Pro free. No newsletter.',
      join: 'Join the waitlist',
      proPlan: <>In the <b>Pro</b> plan, €22.99 a month. Join the waitlist and your first month is free at launch.</>,
      priceSub: 'These final prices apply from launch, cancel monthly. Everyone on the waitlist gets one month of Pro free.',
      tierFine: (t) => (t.id === 'pro' ? 'With the code from the waitlist, the first month is free.' : `${t.amt} a month from launch.`),
      faq: [
        ['When does Blotter launch?', 'Soon. The journal is in its final testing phase. Everyone on the waitlist hears about it first, by e-mail.'],
        ['What do I get from the waitlist?', 'At launch, a personal code for one month of Blotter Pro for free: journal, backtesting and demo prop accounts. We only write to you at launch, no newsletter. You can leave at any time with the link in our e-mails.'],
      ],
      endLede: 'Blotter launches soon. Join the waitlist and at launch you get a code for one month of Blotter Pro for free.',
    },
  },
};

// the closing line: a month of R, drawn across the page
const END_LINE = 'M0 300 C80 296 120 270 180 276 S280 250 330 232 S420 246 470 214 S560 170 620 182 S700 140 760 118 S860 96 920 70 S1000 40 1040 34';

export default async function Home() {
  const lang = getLang(), c = COPY[lang], L = (p) => lp(lang, p);
  const IMG = lang === 'en' ? '/landing/en/' : '/landing/';   // screenshots of the journal in the page's language
  let loggedIn = false;
  let sub = null;
  try {
    const supabase = createClient();
    const { data } = await supabase.auth.getUser();
    loggedIn = !!data.user;
    if (loggedIn) sub = (await supabase.from('subscriptions').select('status,price_id,stripe_subscription_id,trial_end').eq('user_id', data.user.id).maybeSingle()).data;
  } catch {}
  const active = isActive(sub);
  // the offer (3 days free) is always on the page; the buttons only say "testen" to whoever can still start a trial
  const trial = !active && !hadSubscription(sub);
  const start = active ? '/app' : loggedIn ? L('/abo') : L('/login') + '?next=' + L('/abo');
  const startLabel = active ? c.toJournal : trial ? c.tryDays(TRIAL_DAYS) : c.choosePlan;
  const choose = (plan) => (loggedIn ? L('/abo') + '?plan=' + plan : L('/login') + '?next=' + encodeURIComponent(L('/abo') + '?plan=' + plan));
  const phones = ['phone-calendar', 'phone-day', 'phone-learnings', 'phone-outlooks'];
  // before launch the page sells the waitlist: every button leads to the form at the end of the page
  const wl = waitlistMode() ? c.wl : null;
  const JOIN = L('/#warteliste');
  return (
    <>
      <canvas className="light" aria-hidden="true" />
      <Nav loggedIn={loggedIn} />
      <main className="lp">

        {/* 1 · the claim, and the journal as an exploded drawing */}
        <section className="hero" data-scene="hero">
          <div className="wrap hero-in">
            <div className="hero-copy">
              <h1 className="d1"><span className="ln"><span>{c.h1a}</span></span><span className="ln"><span>{c.h1b}</span></span></h1>
              <p className="lede h-rise">{c.lead}</p>
              {wl ? (
                <div className="hero-wl h-rise"><WaitForm lang={lang} source="hero" id="wl-hero" note={wl.heroNote} /></div>
              ) : (
                <>
                  <div className="hero-act h-rise">
                    <a className="btn primary" data-magnet href={start}>{startLabel}</a>
                    <a className="tlink" href="#idee">{c.how}</a>
                  </div>
                  <p className="fine h-rise">{trial ? c.fineTrial : c.fineNew(TRIAL_DAYS)}</p>
                </>
              )}
            </div>
            <div className="stage"><Instrument lang={lang} /></div>
          </div>
        </section>

        {/* 2 · three ways a trade ends: the ledger */}
        <section className="creed" id="idee">
          <div className="wrap">
            <h2 className="d2 creed-h">{c.threeH}</h2>
            <ol className="ledger">
              {c.outcomes.map(([k, name, p]) => (
                <li key={k} className={'lg lg-' + k.toLowerCase()} data-scene="ledger">
                  <b className="lg-k">{k}</b>
                  <span className="lg-t"><span className="lg-n">{name}</span><span className="lg-p">{p}</span></span>
                </li>
              ))}
            </ol>
            <p className="creed-l d2" data-scene="creed"><span className="ln"><span>{c.creedA}</span></span><span className="ln"><span>{c.creedB}</span></span></p>
          </div>
        </section>

        {/* 3 · the journal: the window stays, the phone turns the pages */}
        <section className="show" id="journal" data-scene="show">
          <div className="wrap show-in">
            <div className="show-copy">
              <h2 className="d2">{c.jH}</h2>
              <ol className="steps">
                {c.steps.map(([h, p], i) => (
                  <li key={h} className="step" data-step={i}>
                    <h3 className="d3">{h}</h3>
                    <p>{p}</p>
                    <img className="step-shot" src={IMG + phones[i] + '.webp'} width="780" height="1328" alt={c.shotAlt[i]} loading="lazy" decoding="async" />
                  </li>
                ))}
              </ol>
            </div>
            <div className="show-stage" aria-hidden="true">
              <div className="show-sticky">
                <figure className="desk"><img src={IMG + 'journal-desktop.webp'} width="2400" height="1500" alt="" loading="lazy" decoding="async" /></figure>
                <figure className="phone">
                  {phones.map((p, i) => <img key={p} className={'ph-' + i} src={IMG + p + '.webp'} width="780" height="1328" alt="" loading="lazy" decoding="async" />)}
                </figure>
              </div>
            </div>
          </div>
        </section>

        {/* 4 · backtesting: the replay runs with the scroll */}
        <section className="bt" id="backtesting">
          <div className="wrap sec-head">
            <h2 className="d2">{c.btH}</h2>
            <p className="lede">{c.btSub}</p>
          </div>
          <Replay lang={lang} />
          <div className="wrap">
            <dl className="spec">
              {c.spec.map(([n, u, p]) => (
                <div key={u}><dt><b>{n}</b> {u}</dt><dd>{p}</dd></div>
              ))}
            </dl>
            <div className="plan-line">
              <p>{c.btPlan(TRIAL_DAYS)}</p>
              {wl ? <a className="btn" href={JOIN}>{wl.join}</a> : <a className="btn" href={choose('backtest')}>{trial ? c.btTry : c.btStart}</a>}
            </div>
          </div>
        </section>

        {/* 5 · demo prop accounts: a CFD ticket and a futures account */}
        <section className="prop" id="prop">
          <div className="wrap prop-in">
            <div className="prop-copy">
              <p className="kicker">{c.proKicker}</p>
              <h2 className="d2">{c.proH}</h2>
              <p className="lede">{c.proSub}</p>
              <p className="demo">{c.demo}</p>
              <dl className="pts">
                {c.propPoints.map(([h, p]) => <div key={h}><dt>{h}</dt><dd>{p}</dd></div>)}
              </dl>
            </div>
            <div className="prop-vis" aria-hidden="true" data-scene="prop">
              <div className="obj o-mt">
                <div className="o-h"><span className="o-tg">CFD 50K</span><b className="num">EURUSD</b><small>Demo</small></div>
                <div className="o-oc">
                  <span className="s"><small>SELL</small><span className="num">{c.mt.sellP[0]}<big>{c.mt.sellP[1]}</big><sup>3</sup></span></span>
                  <em className="num">{c.mt.lots}<small>Lots</small></em>
                  <span className="b"><small>BUY</small><span className="num">{c.mt.buyP[0]}<big>{c.mt.buyP[1]}</big><sup>1</sup></span></span>
                </div>
                <div className="o-kv"><span><small>{c.mt.risk}</small><b className="num dn">{c.mt.riskV}</b></span><span><small>{c.mt.ofAcct}</small><b className="num">{c.mt.ofAcctV}</b></span><span><small>{c.mt.margin}</small><b className="num">{c.mt.marginV}</b></span></div>
              </div>
              <div className="obj o-fu">
                <div className="o-h"><span className="o-tg">Futures 50K</span><span className="o-ok">{c.fuActive}</span><small>Demo</small></div>
                <b className="o-bal num">{c.fuBal}</b>
                {c.meters.map(([l, v, w, k]) => <div key={l} className="o-m"><span>{l}<b className="num">{v}</b></span><i className={k} style={{ '--w': w + '%' }} /></div>)}
                <div className="o-ct"><span className="num">MNQ</span>{[1, 2, 3, 5, 10].map((n) => <i key={n} className={'num' + (n === 2 ? ' on' : '')}>{n}</i>)}</div>
              </div>
            </div>
          </div>
          <div className="wrap">
            <div className="plan-line">
              <p>{wl ? wl.proPlan : c.proPlan(TRIAL_DAYS)}</p>
              {wl ? <a className="btn" href={JOIN}>{wl.join}</a> : <a className="btn" href={choose('pro')}>{trial ? c.proTry : c.proStart}</a>}
            </div>
          </div>
        </section>

        {/* 6 · the rest of the journal, as an index */}
        <section className="more">
          <div className="wrap more-in">
            <h2 className="d2">{c.moreH}</h2>
            <dl className="idx">
              {c.more.map(([h, p]) => <div key={h}><dt className="d3">{h}</dt><dd>{p}</dd></div>)}
            </dl>
          </div>
        </section>

        {/* 7 · price: pick a plan on the left, see what it holds on the right */}
        <section className="price" id="preis">
          <div className="wrap">
            <div className="sec-head">
              <h2 className="d2">{c.priceH}</h2>
              <p className="lede">{wl ? wl.priceSub : c.priceSub(TRIAL_DAYS)}</p>
            </div>
            <div className="picker">
              <fieldset className="pk-list">
                <legend className="sr">{c.plansLabel}</legend>
                {c.tiers.map((t) => (
                  <label key={t.id} className={'pk pk-' + t.id}>
                    <input type="radio" name="pk" value={t.id} defaultChecked={t.id === 'pro'} />
                    <span className="pk-n">{t.name}</span>
                    <span className="pk-l">{t.lead}</span>
                    <span className="pk-a"><b>{t.amt}</b><small>{c.perMonth}</small></span>
                  </label>
                ))}
              </fieldset>
              <div className="pk-panels">
                {c.tiers.map((t) => (
                  <div key={t.id} className={'pk-p pk-p-' + t.id}>
                    <p className="pk-h">{c.incl}</p>
                    <ul>{t.list.map((x) => <li key={x}>{x}</li>)}</ul>
                    {wl ? <a className="btn primary" data-magnet href={JOIN}>{wl.join}</a>
                      : <a className="btn primary" data-magnet href={choose(t.id)}>{trial ? c.tryDays(TRIAL_DAYS) : t.id === 'pro' ? c.proStart : t.id === 'backtest' ? c.btStart : c.journalStart}</a>}
                    <p className="fine">{wl ? wl.tierFine(t) : trial ? c.then(TRIAL_DAYS, t.amt) : t.amt + ' ' + c.perMonth}</p>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </section>

        {/* 8 · questions */}
        <section className="faq" id="fragen">
          <div className="wrap faq-in">
            <div className="faq-head"><h2 className="d2">{c.faqH}</h2><p className="lede">{c.faqSub}</p></div>
            <div className="qa">
              {[...(wl ? wl.faq : []), ...c.faq(TRIAL_DAYS)].map(([q, a]) => <details key={q}><summary><span>{q}</span><i aria-hidden="true" /></summary><p>{a}</p></details>)}
            </div>
          </div>
        </section>

        {/* 9 · the close: a month of R drawn across the page */}
        <section className={'end' + (wl ? ' end-wl' : '')} data-scene="end">
          <svg className="end-line" viewBox="0 0 1040 340" preserveAspectRatio="none" aria-hidden="true"><path d={END_LINE} pathLength="1" /></svg>
          <div className="wrap end-in" id={wl ? 'warteliste' : undefined}>
            <h2 className="d1">{c.endH}</h2>
            {wl ? (
              <div className="end-act end-wl-act">
                <p className="lede">{wl.endLede}</p>
                <WaitForm lang={lang} source="end" id="wl-end" />
              </div>
            ) : (
              <div className="end-act"><a className="btn primary" data-magnet href={start}>{startLabel}</a><p className="fine">{trial ? c.endFineTrial : c.endFineNew(TRIAL_DAYS)}</p></div>
            )}
          </div>
        </section>
      </main>
      <Footer />
      <Scenes />
    </>
  );
}
