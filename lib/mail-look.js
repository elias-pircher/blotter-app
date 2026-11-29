// The look of every Blotter e-mail, in the website's "night desk" hand: a night-blue band with the three-candle mark
// on top, a white sheet below, dark type, one dark button. Built from tables and inline styles only, so it holds up
// in Gmail, Apple Mail and Outlook; the mark is drawn with table cells because most mail apps don't show SVG.

export const C = {
  page: '#EEF3F7', night: '#061222', sheet: '#FFFFFF', line: '#DCE6EE',
  ink: '#061222', text: '#3A4B5C', small: '#6B7E90', faint: '#8A9AAA',
  ice: '#EEF3F7', iceLine: '#CFE1EE', signal: '#447794',
};
const SANS = "Arial,Helvetica,sans-serif";
const MONO = "'Courier New',Courier,monospace";

export const esc = (s) => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

// the mark: three candles stepping up
const candle = (h, color, last) =>
  `<td valign="bottom" style="padding:0 ${last ? 0 : 3}px 0 0;"><div style="width:5px;height:${h}px;background:${color};border-radius:1px;font-size:0;line-height:0;">&nbsp;</div></td>`;
const MARK = `<table role="presentation" cellpadding="0" cellspacing="0" style="border-collapse:collapse;"><tr>${candle(7, '#447794')}${candle(11, '#7FA9C4')}${candle(15, '#CFE1EE', true)}</tr></table>`;

export const FOOT = { de: 'Blotter, das Trading Journal. blotterjournal.com', en: 'Blotter, the trading journal. blotterjournal.com' };

// the whole e-mail around the given rows; `inner` is a string of <tr> rows inside the white sheet
export function frame({ lang = 'de', title, preheader = '', inner, width = 480 }) {
  const en = lang === 'en';
  return `<!doctype html>
<html lang="${en ? 'en' : 'de'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light only"><meta name="supported-color-schemes" content="light"><title>${esc(title)}</title></head>
<body style="margin:0;padding:0;background:${C.page};">
${preheader ? `<div style="display:none;max-height:0;overflow:hidden;opacity:0;">${esc(preheader)}</div>` : ''}
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:${C.page};">
<tr><td align="center" style="padding:32px 16px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:${width}px;background:${C.sheet};border-radius:12px;border:1px solid ${C.line};border-collapse:separate;">
<tr><td style="background:${C.night};border-radius:11px 11px 0 0;padding:18px 28px;">
<table role="presentation" cellpadding="0" cellspacing="0" style="border-collapse:collapse;"><tr>
<td valign="bottom" style="padding:0 10px 2px 0;">${MARK}</td>
<td valign="middle" style="font-family:${SANS};font-size:18px;font-weight:bold;color:${C.ice};letter-spacing:.2px;">Blotter</td>
</tr></table>
</td></tr>
${inner}
</table>
<p style="margin:16px 0 0 0;font-family:${SANS};font-size:12px;line-height:1.5;color:${C.faint};">${esc(en ? FOOT.en : FOOT.de)}</p>
</td></tr></table>
</body></html>`;
}

// building blocks, each a row of the white sheet or a piece inside one
export const row = (html, pad = '0 28px') => `<tr><td style="padding:${pad};font-family:${SANS};">${html}</td></tr>`;
export const h1 = (t, size = 23) => `<h1 style="margin:0 0 10px 0;font-family:${SANS};font-size:${size}px;line-height:1.25;font-weight:bold;letter-spacing:-.3px;color:${C.ink};">${t}</h1>`;
export const p = (t, extra = '') => `<p style="margin:0 0 14px 0;font-family:${SANS};font-size:15px;line-height:1.6;color:${C.text};${extra}">${t}</p>`;
export const small = (t, extra = '') => `<p style="margin:0 0 10px 0;font-family:${SANS};font-size:13px;line-height:1.55;color:${C.small};${extra}">${t}</p>`;
export const codeBox = (code) => `<div style="font-family:${MONO};font-size:32px;font-weight:bold;letter-spacing:8px;color:${C.ink};background:${C.ice};border:1px solid ${C.iceLine};border-radius:10px;padding:14px 10px;text-align:center;">${esc(code)}</div>`;
export const button = (href, label) => `<a href="${esc(href)}" style="display:inline-block;background:${C.night};color:#FFFFFF;font-family:${SANS};font-size:16px;font-weight:bold;text-decoration:none;padding:14px 28px;border-radius:10px;">${esc(label)}</a>`;
export const quote = (msg) => `<div style="margin:0 0 16px 0;padding:14px 16px;border-left:3px solid ${C.signal};background:#F4F8FB;border-radius:0 8px 8px 0;font-family:${SANS};font-size:15px;line-height:1.55;color:${C.ink};white-space:pre-wrap;">${esc(msg)}</div>`;
