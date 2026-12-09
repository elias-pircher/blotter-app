import { NextResponse } from 'next/server';

// Shared by the waitlist routes: a fetch from the page gets JSON, a plain form post (no JavaScript)
// is sent on to /warteliste with the result in the address.
export const wantsJson = (req) => (req.headers.get('accept') || '').includes('application/json');

export function sameOrigin(req) {
  const origin = req.headers.get('origin');
  return !origin || origin === new URL(req.url).origin;
}

export async function readForm(req) {
  try { return await req.formData(); } catch { return new FormData(); }
}

export function respond(req, { lang, state, ok }) {
  if (wantsJson(req)) {
    const status = ok ? 200 : state === 'email' || state === 'ungueltig' ? 400 : state === 'rate' ? 429 : 503;
    return NextResponse.json({ ok, state }, { status, headers: { 'Cache-Control': 'no-store' } });
  }
  const dest = new URL((lang === 'en' ? '/en' : '') + '/warteliste', new URL(req.url).origin);
  dest.searchParams.set('s', state);
  return NextResponse.redirect(dest, 303);
}

export const forbidden = () => new NextResponse('Ungültige Anfrage', { status: 403 });
