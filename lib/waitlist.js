import { createAdminClient } from '@/lib/supabase/admin';
import { MAIL_FROM, sendMail } from '@/lib/mail';
import { logMail } from '@/lib/mail-log';
import { secret } from '@/lib/secrets';
import { frame, row, h1, p, small, button, FOOT, esc } from '@/lib/mail-look';

// The waitlist until launch (table public.waitlist, only reachable with the service key).
// Double opt-in: an address only counts once its owner clicked the link in the confirmation e-mail.
// Unconfirmed entries are deleted after 7 days. At launch every confirmed entry gets a code for one month of Pro.

export const WAITLIST_FROM = process.env.MAIL_FROM_WAITLIST || MAIL_FROM.replace(/<[^@<>]+@/, '<warteliste@');
const PENDING_DAYS = 7;
const RESEND_AFTER_MS = 2 * 60 * 1000;   // the same address gets a new confirmation e-mail at most every 2 minutes
const PER_IP_PER_HOUR = 8;
const ALL_PER_HOUR = 200;                // a ceiling for the whole form, so nobody can use it to flood inboxes

export const normEmail = (v) => String(v || '').trim().toLowerCase().slice(0, 254);
export const validEmail = (e) => e.length <= 254 && /^[^\s@<>()"',;:]+@[^\s@<>()"',;:]+\.[a-z]{2,}$/i.test(e);
export const validToken = (t) => typeof t === 'string' && /^[a-f0-9]{48}$/.test(t);

function newToken() {
  const b = new Uint8Array(24);
  crypto.getRandomValues(b);
  return Array.from(b, (x) => x.toString(16).padStart(2, '0')).join('');
}

// The visitor's IP, only ever stored as a keyed hash (and deleted after a day).
async function ipKey(req) {
  const ip = (req.headers.get('x-real-ip') || req.headers.get('x-forwarded-for') || '').split(',')[0].trim() || 'unknown';
  const enc = new TextEncoder();
  const k = await crypto.subtle.importKey('raw', enc.encode(secret('SUPABASE_SERVICE_ROLE_KEY') || 'blotter'), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const sig = await crypto.subtle.sign('HMAC', k, enc.encode('waitlist-ip:' + ip));
  return 'ip:' + Array.from(new Uint8Array(sig).slice(0, 16), (x) => x.toString(16).padStart(2, '0')).join('');
}

// true when this visitor (or the form as a whole) has sent too many requests in the last hour
async function tooMany(db, req) {
  const key = await ipKey(req);
  const hour = new Date(Date.now() - 36e5).toISOString();
  const [mine, all] = await Promise.all([
    db.from('waitlist_hits').select('id', { count: 'exact', head: true }).eq('key', key).gte('at', hour),
    db.from('waitlist_hits').select('id', { count: 'exact', head: true }).gte('at', hour),
  ]);
  if ((mine.count ?? 0) >= PER_IP_PER_HOUR || (all.count ?? 0) >= ALL_PER_HOUR) return true;
  await db.from('waitlist_hits').insert({ key });
  return false;
}

// housekeeping, now and then: old counters and unconfirmed entries go
async function tidy(db) {
  if (Math.random() > 0.1) return;
  await db.from('waitlist_hits').delete().lt('at', new Date(Date.now() - 864e5).toISOString());
  await db.from('waitlist').delete().eq('status', 'pending').lt('created_at', new Date(Date.now() - PENDING_DAYS * 864e5).toISOString());
}

export function buildConfirmEmail({ link, leaveLink, lang = 'de' }) {
  const en = lang === 'en';
  const subject = en ? 'Confirm your place on the Blotter waitlist' : 'Bestätige deinen Platz auf der Blotter-Warteliste';
  const title = en ? 'One click and you’re on the list' : 'Ein Klick, dann stehst du auf der Liste';
  const paras = en ? [
    'Confirm your e-mail address and you’re on the waitlist for Blotter, the trading journal that measures whether you follow your system.',
    'When Blotter launches, we’ll send you a code for one month of Blotter Pro for free: journal, backtesting and demo prop accounts.',
  ] : [
    'Bestätige deine E-Mail-Adresse, dann stehst du auf der Warteliste für Blotter, das Trading Journal, das misst, ob du deinem System folgst.',
    'Zum Start schicken wir dir einen Code für einen Monat Blotter Pro gratis: Journal, Backtesting und Demo-Prop-Konten.',
  ];
  const cta = en ? 'Confirm e-mail address' : 'E-Mail-Adresse bestätigen';
  const leave = en ? 'Already confirmed and changed your mind?' : 'Schon bestätigt und doch kein Interesse mehr?';
  const leaveLabel = en ? 'Leave the waitlist' : 'Von der Warteliste austragen';
  const why = en
    ? `Someone entered this address on blotterjournal.com. If that wasn’t you, ignore this e-mail: without confirmation the address is deleted after ${PENDING_DAYS} days.`
    : `Jemand hat diese Adresse auf blotterjournal.com eingetragen. Warst du das nicht, ignoriere diese E-Mail: Ohne Bestätigung wird die Adresse nach ${PENDING_DAYS} Tagen gelöscht.`;
  const html = frame({
    lang, title: subject,
    preheader: en ? 'Confirm and get one month of Blotter Pro free at launch.' : 'Bestätigen und zum Start einen Monat Blotter Pro gratis bekommen.',
    inner: [
      row(h1(esc(title)) + paras.map((x) => p(esc(x))).join(''), '26px 28px 0 28px'),
      `<tr><td align="center" style="padding:10px 28px 4px 28px;">${button(link, cta)}</td></tr>`,
      row(small(esc(why)) + small(`${esc(leave)} <a href="${esc(leaveLink)}" style="color:#6B7E90;">${esc(leaveLabel)}</a>`, 'margin:0;'), '22px 28px 26px 28px'),
    ].join('\n'),
  });
  const text = [en ? 'Hi,' : 'Hallo,', '', ...paras.flatMap((x) => [x, '']), cta + ':', link, '', why, '', `${leave} ${leaveLabel}:`, leaveLink, '', en ? FOOT.en : FOOT.de].join('\n');
  return { subject, html, text };
}

// Puts an address on the list (unconfirmed) and sends the confirmation e-mail.
// Returns 'sent' (also when the address was already confirmed, so the form never reveals who is on the list),
// or an error: 'email', 'rate', 'mail', 'server'.
export async function joinWaitlist({ req, email, lang, source, base }) {
  if (!validEmail(email)) return 'email';
  const db = createAdminClient();
  if (await tooMany(db, req)) return 'rate';
  await tidy(db);

  let { data: entry, error } = await db.from('waitlist').select('id,status,token,mailed_at,lang').eq('email', email).maybeSingle();
  if (error) return 'server';
  if (entry?.status === 'confirmed') return 'sent';
  if (entry?.mailed_at && Date.now() - new Date(entry.mailed_at).getTime() < RESEND_AFTER_MS) return 'sent';
  if (!entry) {
    const ins = await db.from('waitlist').insert({ email, lang, source, token: newToken() }).select('id,status,token,lang').single();
    if (ins.error) {
      // the same address arrived twice at once: the other request sends the e-mail
      if (ins.error.code === '23505') return 'sent';
      return 'server';
    }
    entry = ins.data;
  } else if (entry.lang !== lang) {
    await db.from('waitlist').update({ lang }).eq('id', entry.id);
  }

  const page = `${base}${lang === 'en' ? '/en' : ''}/warteliste`;
  const mail = buildConfirmEmail({ link: `${page}?t=${entry.token}`, leaveLink: `${page}?abmelden=${entry.token}`, lang });
  try {
    const slot = Math.floor(Date.now() / RESEND_AFTER_MS);
    const { id } = await sendMail({ to: email, ...mail, from: WAITLIST_FROM, tag: 'waitlist', idempotencyKey: `waitlist-${entry.id}-${slot}`, budgetMs: 6000 });
    await db.from('waitlist').update({ mailed_at: new Date().toISOString() }).eq('id', entry.id);
    await logMail({ email, kind: 'waitlist', resend_id: id, status: 'sent' });
    return 'sent';
  } catch (e) {
    console.error('Warteliste: E-Mail nicht gesendet', e?.status || '', e?.code || '');
    await logMail({ email, kind: 'waitlist', status: 'error' });
    return 'mail';
  }
}

// the link in the confirmation e-mail: 'ok' or 'invalid'
export async function confirmWaitlist(token) {
  if (!validToken(token)) return 'invalid';
  const db = createAdminClient();
  const { data, error } = await db.from('waitlist').select('id,status').eq('token', token).maybeSingle();
  if (error) throw error;
  if (!data) return 'invalid';
  if (data.status !== 'confirmed') {
    const up = await db.from('waitlist').update({ status: 'confirmed', confirmed_at: new Date().toISOString() }).eq('id', data.id);
    if (up.error) throw up.error;
  }
  return 'ok';
}

// leaving the list deletes the entry completely: 'ok' (also when it was already gone) or 'invalid'
export async function leaveWaitlist(token) {
  if (!validToken(token)) return 'invalid';
  const db = createAdminClient();
  const { error } = await db.from('waitlist').delete().eq('token', token);
  if (error) throw error;
  return 'ok';
}
