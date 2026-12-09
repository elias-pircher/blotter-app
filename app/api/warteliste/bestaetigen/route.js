import { confirmWaitlist } from '@/lib/waitlist';
import { forbidden, readForm, respond, sameOrigin } from '../respond';

export const dynamic = 'force-dynamic';

// The button behind the link in the confirmation e-mail. A POST, so mail scanners that open links don't confirm.
export async function POST(req) {
  if (!sameOrigin(req)) return forbidden();
  const form = await readForm(req);
  const lang = form.get('lang') === 'en' ? 'en' : 'de';
  let state;
  try {
    state = (await confirmWaitlist(String(form.get('t') || ''))) === 'ok' ? 'bestaetigt' : 'ungueltig';
  } catch (e) {
    console.error('Warteliste: Bestätigung fehlgeschlagen', e?.code || '');
    state = 'server';
  }
  return respond(req, { lang, ok: state === 'bestaetigt', state });
}
