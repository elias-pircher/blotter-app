import { joinWaitlist, normEmail } from '@/lib/waitlist';
import { siteUrl } from '@/lib/env';
import { forbidden, readForm, respond, sameOrigin } from './respond';

export const dynamic = 'force-dynamic';

const SOURCES = ['hero', 'end', 'page', 'zugang'];

// The waitlist form: e-mail address in, confirmation e-mail out.
export async function POST(req) {
  if (!sameOrigin(req)) return forbidden();
  const form = await readForm(req);
  const lang = form.get('lang') === 'en' ? 'en' : 'de';
  const source = SOURCES.includes(String(form.get('quelle'))) ? String(form.get('quelle')) : 'page';
  let state;
  if (String(form.get('website') || '').trim()) {
    state = 'sent'; // the hidden field only bots fill in: pretend it worked
  } else {
    try {
      state = await joinWaitlist({ req, email: normEmail(form.get('email')), lang, source, base: siteUrl(req) });
    } catch (e) {
      console.error('Warteliste: Eintrag fehlgeschlagen', e?.code || '');
      state = 'server';
    }
  }
  const ok = state === 'sent';
  return respond(req, { lang, ok, state: ok ? 'gesendet' : state });
}
