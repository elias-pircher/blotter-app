import { leaveWaitlist } from '@/lib/waitlist';
import { forbidden, readForm, respond, sameOrigin } from '../respond';

export const dynamic = 'force-dynamic';

// Leaving the waitlist deletes the entry.
export async function POST(req) {
  if (!sameOrigin(req)) return forbidden();
  const form = await readForm(req);
  const lang = form.get('lang') === 'en' ? 'en' : 'de';
  let state;
  try {
    state = (await leaveWaitlist(String(form.get('t') || ''))) === 'ok' ? 'abgemeldet' : 'ungueltig';
  } catch (e) {
    console.error('Warteliste: Austragen fehlgeschlagen', e?.code || '');
    state = 'server';
  }
  return respond(req, { lang, ok: state === 'abgemeldet', state });
}
