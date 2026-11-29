// The hero's object: the journal drawn as an exploded view. Five planes of one window (frame, month header,
// calendar, the open trade, the equity curve) float apart in space; motion.js tilts them with the pointer and
// lays them together as the hero scrolls away. Everything is sized in em: 1em is 1% of the stage width.

const T = {
  de: { tabs: ['Kalender', 'Learnings', 'Outlooks', 'Backtesting', 'Prop'], month: 'November 2026', wd: ['Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So'],
    win: 'Win-Rate', winV: '67 %', week: 'KW', sum: 'Summe', sumV: '+14,6 R', day: 'Fr, 13. Nov', pair: 'NQ Long', r: '+2,4 R', setup: 'Breakout, 15:42 Uhr',
    entry: 'Entry', stop: 'Stop', target: 'Ziel', eq: 'Equity in R, November', note: 'Nach Plan, nicht eingegriffen.' },
  en: { tabs: ['Calendar', 'Learnings', 'Outlooks', 'Backtesting', 'Prop'], month: 'November 2026', wd: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
    win: 'Win rate', winV: '67%', week: 'Wk', sum: 'Total', sumV: '+14.6 R', day: 'Fri, 13 Nov', pair: 'NQ long', r: '+2.4 R', setup: 'Breakout, 15:42',
    entry: 'Entry', stop: 'Stop', target: 'Target', eq: 'Equity in R, November', note: 'To plan, hands off.' },
};

// November 2026 from Monday 26 October; what each trading day ended in (t = TP, b = BE, s = SL)
const DAYS = (() => {
  const out = [], marks = {
    2: 'ts', 3: 't', 4: 'b', 5: 'tt', 6: 's', 9: 't', 10: 'tb', 11: 't', 12: 's', 13: 't',
    16: 'tt', 17: 'b', 18: 'ts', 19: 't', 20: 'tb', 23: 's', 24: 't', 25: 'tt', 26: 's', 27: 't',
  };
  for (let i = 0; i < 35; i++) {
    const d = i - 6;                                  // 26 Oct is index 0, 1 Nov is index 6
    const inMonth = d >= 1 && d <= 30;
    const n = inMonth ? d : d < 1 ? 31 + d : d - 30;
    out.push({ n, inMonth, m: inMonth ? marks[d] || '' : '', today: d === 13, wk: i % 7 >= 5 });
  }
  return out;
})();
const WEEKS = ['44', '45', '46', '47', '48'];
const WEEK_SUM = ['+1,2', '+3,4', '+2,4', '+5,0', '+2,6'];

// the equity curve over the month, in the window's coordinates (1000 × 640)
const EQ = [[60, 560], [130, 540], [190, 552], [250, 505], [310, 470], [360, 486], [420, 430], [480, 402], [530, 418], [590, 356], [650, 330], [700, 342], [760, 280], [820, 250], [870, 262], [930, 196]];
const EQ_D = EQ.map(([x, y], i) => (i ? 'L' : 'M') + x + ' ' + y).join(' ');

// a few five-minute candles for the trade card: a dip, then the run to the target
const MINI = [[30, 26, 40, 22, 44], [36, 30, 38, 26, 42], [32, 36, 30, 28, 40], [36, 28, 40, 24, 44], [28, 22, 30, 18, 34], [22, 16, 24, 12, 28], [16, 10, 18, 6, 20], [10, 6, 12, 2, 14]];

export function Instrument({ lang = 'de' }) {
  const t = T[lang === 'en' ? 'en' : 'de'], en = lang === 'en';
  const wd = t.wd, px = (de, e) => (en ? e : de);
  return (
    <div className="inst" aria-hidden="true">
      <div className="rig">
        {/* 0 · the window: frame, tabs */}
        <div className="pl pl0">
          <div className="i-top">
            <span className="i-mark"><i /><i /><i /></span>
            <b className="i-name">Blotter</b>
            <span className="i-tabs">{t.tabs.map((x, k) => <span key={x} className={k === 0 ? 'on' : ''}>{x}</span>)}</span>
            <span className="i-av" />
          </div>
          <div className="i-ghost">
            <span /><span /><span />
          </div>
        </div>

        {/* 1 · the calendar */}
        <div className="pl pl1">
          <div className="i-cal">
            {wd.map((w) => <span key={w} className="i-wd">{w}</span>)}
            <span className="i-wd i-wk">{t.week}</span>
            {[0, 1, 2, 3, 4].map((row) => (
              <div key={row} className="i-row">
                {DAYS.slice(row * 7, row * 7 + 7).map((d, k) => (
                  <span key={k} className={'i-d' + (d.inMonth ? '' : ' out') + (d.wk ? ' we' : '') + (d.today ? ' now' : '')}>
                    <em>{d.n}</em>
                    {d.m && <span className="i-m">{d.m.split('').map((c, j) => <i key={j} className={c} />)}</span>}
                  </span>
                ))}
                <span className="i-d i-ws"><em>{WEEKS[row]}</em><b>{en ? WEEK_SUM[row].replace(',', '.') : WEEK_SUM[row]} R</b></span>
              </div>
            ))}
          </div>
        </div>

        {/* 2 · the month header */}
        <div className="pl pl2">
          <div className="i-head">
            <b className="i-month">{t.month}</b>
            <span className="i-win">
              <svg viewBox="0 0 40 40" className="i-ring"><circle cx="20" cy="20" r="16" /><circle cx="20" cy="20" r="16" className="tp" pathLength="100" /><circle cx="20" cy="20" r="16" className="be" pathLength="100" /><circle cx="20" cy="20" r="16" className="sl" pathLength="100" /></svg>
              <span><small>{t.win}</small><b>{t.winV}</b></span>
            </span>
            <span className="i-counts"><span className="c-tp">18 TP</span><span className="c-be">4 BE</span><span className="c-sl">5 SL</span></span>
            <span className="i-sum"><small>{t.sum}</small><b>{t.sumV}</b></span>
          </div>
        </div>

        {/* 3 · the open trade */}
        <div className="pl pl3">
          <div className="i-trade">
            <div className="i-th"><small>{t.day}</small><span className="i-tp">TP</span></div>
            <b className="i-pair">{t.pair}</b>
            <b className="i-r">{t.r}</b>
            <svg className="i-mini" viewBox="0 0 92 48" preserveAspectRatio="none">
              <line x1="0" x2="92" y1="6" y2="6" className="tg" />
              <line x1="0" x2="92" y1="30" y2="30" className="en" />
              <line x1="0" x2="92" y1="42" y2="42" className="st" />
              {MINI.map(([o, c, h1, h, l], i) => {
                const x = 6 + i * 11, up = c < o;
                return <g key={i} className={up ? 'u' : 'd'}><line x1={x} x2={x} y1={h} y2={l} /><rect x={x - 3} y={Math.min(o, c)} width="6" height={Math.max(1.5, Math.abs(c - o))} rx=".6" /></g>;
              })}
            </svg>
            <div className="i-lv"><span><small>{t.entry}</small>{px('21.482,25', '21,482.25')}</span><span><small>{t.stop}</small>{px('21.464,00', '21,464.00')}</span><span><small>{t.target}</small>{px('21.526,00', '21,526.00')}</span></div>
            <p className="i-note">{t.setup}<br />{t.note}</p>
          </div>
        </div>

        {/* 4 · the equity curve, drawn in light */}
        <div className="pl pl4">
          <svg className="i-eq" viewBox="0 0 1000 640" preserveAspectRatio="none">
            <path d={EQ_D} className="glow" pathLength="1" />
            <path d={EQ_D} className="ln" pathLength="1" />
          </svg>
          <span className="i-dot" style={{ left: '93%', top: (196 / 640 * 100).toFixed(2) + '%' }} />
          <small className="i-eqlab">{t.eq}</small>
        </div>
      </div>
    </div>
  );
}
