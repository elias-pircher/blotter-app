import { MAIL_FROM, sendMail } from '@/lib/mail';
import { frame as look, row, h1, p as para, quote as q, C, FOOT } from '@/lib/mail-look';
import { logMail } from '@/lib/mail-log';

// Support requests from the help page: one e-mail to the team (reply goes straight to the customer)
// and a confirmation with the ticket number to the customer.

export const TOPICS = {
  nutzung: 'Frage zur Nutzung',
  fehler: 'Fehler melden',
  abo: 'Abo & Zahlung',
  konto: 'Konto & Daten',
  idee: 'Idee oder Wunsch',
  sonstiges: 'Sonstiges',
};
const TOPICS_EN = {
  nutzung: 'Question about using Blotter',
  fehler: 'Report a bug',
  abo: 'Plan & payment',
  konto: 'Account & data',
  idee: 'Idea or wish',
  sonstiges: 'Other',
};
// where requests go; set in Vercel. Without it the request is only stored in support_tickets.
export const supportInbox = () => (process.env.SUPPORT_EMAIL || '').trim();
const DOMAIN = (MAIL_FROM.match(/@([^>\s]+)/) || [])[1] || 'blotterjournal.com';
const FROM = process.env.MAIL_FROM_SUPPORT || `Blotter Support <support@${DOMAIN}>`;

const esc = (s) => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const when = (d) => new Date(d).toLocaleString('de-AT', { dateStyle: 'long', timeStyle: 'short', timeZone: 'Europe/Vienna' });

// the e-mail around the given body, in the shared Blotter look
const frame = (subject, inner, lang = 'de') => look({ lang, title: subject, width: 560, inner: row(inner, '26px 28px 14px 28px') });
const P = (t, extra = '') => para(t, extra);
const quote = (msg) => q(msg);

// to the team: everything needed to answer, the reply goes to the customer
export function buildTeamEmail({ id, topic, subject, message, email, account, meta, at, lang }) {
  const subj = `[#${id}]${lang === 'en' ? ' [EN]' : ''} ${TOPICS[topic] || topic}: ${subject}`;
  const rows = [
    ['Ticket', '#' + id],
    ['Thema', TOPICS[topic] || topic],
    ['Von', email],
    ['Sprache', lang === 'en' ? 'Englisch (bitte auf Englisch antworten)' : 'Deutsch'],
    ['Eingegangen', when(at)],
    ['Abo', account],
    ...(meta ? Object.entries(meta).map(([k, v]) => [k, String(v)]) : [['Technik', 'nicht mitgesendet']]),
  ];
  const table = `<table role="presentation" cellpadding="0" cellspacing="0" style="width:100%;font-size:13px;line-height:1.5;color:${C.text};border-top:1px solid ${C.line};">${rows.map(([k, v]) => `<tr><td style="padding:6px 12px 6px 0;color:${C.faint};white-space:nowrap;vertical-align:top;">${esc(k)}</td><td style="padding:6px 0;word-break:break-word;">${esc(v)}</td></tr>`).join('')}</table>`;
  const html = frame(subj, `${h1(esc(subject), 20)}
${P(esc(TOPICS[topic] || topic) + ' · Ticket #' + esc(id), 'font-size:13px;color:' + C.faint + ';')}
${quote(message)}
${P('Antworte einfach auf diese E-Mail, die Antwort geht direkt an ' + esc(email) + '.', 'font-size:13px;')}
${table}`);
  const text = [`Ticket #${id} · ${TOPICS[topic] || topic}`, `Betreff: ${subject}`, `Von: ${email}`, '', message, '', ...rows.map(([k, v]) => `${k}: ${v}`)].join('\n');
  return { subject: subj, html, text };
}

// to the customer: the ticket number and a copy of the request
export function buildConfirmEmail({ id, topic, subject, message, lang }, canReply = true) {
  if (lang === 'en') return buildConfirmEmailEn({ id, topic, subject, message }, canReply);
  const subj = `Deine Anfrage ist angekommen (#${id})`;
  const html = frame(subj, `${h1('Danke für deine Nachricht')}
${P('Wir haben deine Anfrage erhalten und melden uns per E-Mail bei dir. Deine Ticketnummer ist <b style="color:${C.ink};">#' + esc(id) + '</b>.')}
${P('<b style="color:${C.ink};">' + esc(subject) + '</b> · ' + esc(TOPICS[topic] || topic), 'margin-bottom:8px;font-size:14px;')}
${quote(message)}
${P(canReply ? 'Willst du noch etwas ergänzen? Antworte einfach auf diese E-Mail.' : 'Bitte antworte nicht auf diese E-Mail. Für Ergänzungen schick uns im Journal unter Hilfe eine neue Anfrage.', 'font-size:13px;color:' + C.small + ';')}`);
  const text = ['Hallo,', '', `wir haben deine Anfrage erhalten und melden uns per E-Mail bei dir. Deine Ticketnummer ist #${id}.`, '', `${subject} · ${TOPICS[topic] || topic}`, '', message, '', canReply ? 'Willst du noch etwas ergänzen? Antworte einfach auf diese E-Mail.' : 'Bitte antworte nicht auf diese E-Mail. Für Ergänzungen schick uns im Journal unter Hilfe eine neue Anfrage.', '', FOOT.de].join('\n');
  return { subject: subj, html, text };
}

function buildConfirmEmailEn({ id, topic, subject, message }, canReply) {
  const subj = `Your request has arrived (#${id})`;
  const t = TOPICS_EN[topic] || topic;
  const close = canReply ? 'Want to add something? Just reply to this e-mail.' : 'Please don’t reply to this e-mail. To add something, send us a new request in the journal under Help.';
  const html = frame(subj, `${h1('Thanks for your message')}
${P('We have received your request and will get back to you by e-mail. Your ticket number is <b style="color:${C.ink};">#' + esc(id) + '</b>.')}
${P('<b style="color:${C.ink};">' + esc(subject) + '</b> · ' + esc(t), 'margin-bottom:8px;font-size:14px;')}
${quote(message)}
${P(close, 'font-size:13px;color:' + C.small + ';')}`, 'en');
  const text = ['Hi,', '', `we have received your request and will get back to you by e-mail. Your ticket number is #${id}.`, '', `${subject} · ${t}`, '', message, '', close, '', FOOT.en].join('\n');
  return { subject: subj, html, text };
}

export async function mailTeam(ticket) {
  const to = supportInbox();
  if (!to) return false;
  const mail = buildTeamEmail(ticket);
  const { id } = await sendMail({ to, ...mail, from: FROM, replyTo: ticket.email, tag: 'support', idempotencyKey: `ticket-${ticket.id}-team`, budgetMs: 4000 });
  await logMail({ email: to, kind: 'support', resend_id: id, status: 'sent' });
  return true;
}

export async function mailCustomer(ticket) {
  const inbox = supportInbox();
  const mail = buildConfirmEmail(ticket, !!inbox);
  const { id } = await sendMail({ to: ticket.email, ...mail, from: FROM, replyTo: inbox || undefined, tag: 'support', idempotencyKey: `ticket-${ticket.id}-confirm`, budgetMs: 4000 });
  await logMail({ email: ticket.email, kind: 'support', resend_id: id, status: 'sent' });
  return true;
}
