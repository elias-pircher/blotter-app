import { stripe } from '@/lib/stripe';
import { MAIL_FROM, sendMail } from '@/lib/mail';
import { logMail } from '@/lib/mail-log';
import { planIn, planOfPrice, when, dayShort } from '@/lib/plans';
import { frame, row, h1, p, small, button, FOOT, esc } from '@/lib/mail-look';

// The e-mail about the end of the free trial. Stripe sends customer.subscription.trial_will_end
// (by default 3 days before the end, so for a 3-day trial right when it starts); we answer with
// the exact date, the price after the trial and how to cancel before anything is charged.

const ABO_FROM = process.env.MAIL_FROM_ABO || MAIL_FROM.replace(/<[^@<>]+@/, '<abo@');

export function buildTrialEmail({ planName, price, endIso, link, lang = 'de' }) {
  const en = lang === 'en';
  const subject = en ? `Your Blotter trial runs until ${dayShort(endIso, lang)}` : `Dein Blotter-Test läuft bis ${dayShort(endIso)}`;
  const title = en ? 'Your free trial is running' : 'Dein kostenloser Test läuft';
  const paras = en ? [
    `You are trying ${planName} for free. The trial ends on ${when(endIso, lang)}.`,
    `After that we charge ${price} a month through Stripe. The plan can be cancelled monthly, with no minimum term.`,
    'If Blotter isn’t for you, cancel before the trial ends under “Manage plan”. Then nothing is charged.',
  ] : [
    `Du testest ${planName} gerade kostenlos. Der Test endet am ${when(endIso)}.`,
    `Danach buchen wir ${price.replace(/ /g, ' ')} im Monat über Stripe ab. Das Abo ist monatlich kündbar, ohne Mindestlaufzeit.`,
    'Wenn Blotter nichts für dich ist, kündige vor dem Ende des Tests unter „Abo verwalten“. Dann wird nichts abgebucht.',
  ];
  const why = en ? 'You are getting this e-mail because you started a free trial of Blotter on blotterjournal.com.' : 'Du bekommst diese E-Mail, weil du auf blotterjournal.com einen kostenlosen Test von Blotter gestartet hast.';
  const manage = en ? 'Manage plan' : 'Abo verwalten';
  const html = frame({
    lang, title: subject,
    preheader: en ? `Trial until ${when(endIso, lang)}, then ${price} a month.` : `Test bis ${when(endIso)}, danach ${price} im Monat.`,
    inner: [
      row(h1(esc(title)) + paras.map((x) => p(esc(x))).join(''), '26px 28px 0 28px'),
      `<tr><td align="center" style="padding:10px 28px 4px 28px;">${button(link, manage)}</td></tr>`,
      row(small(esc(why), 'margin:0;'), '22px 28px 26px 28px'),
    ].join('\n'),
  });
  const text = [en ? 'Hi,' : 'Hallo,', '', ...paras.flatMap((p) => [p, '']), manage + ':', link, '', why, '', en ? FOOT.en : FOOT.de].join('\n');
  return { subject, html, text };
}

// sub: the Stripe subscription. Returns true when an e-mail went out.
export async function sendTrialMail(sub, base) {
  if (!sub || sub.status !== 'trialing' || !sub.trial_end || sub.cancel_at_period_end) return false;
  const customerId = typeof sub.customer === 'string' ? sub.customer : sub.customer?.id;
  const customer = await stripe().customers.retrieve(customerId);
  const to = customer && !customer.deleted ? customer.email : null;
  if (!to) return false;
  // the language the customer checked out in (set as the Stripe customer's preferred locale)
  const lang = (customer.preferred_locales || [])[0] === 'en' ? 'en' : 'de';
  const plan = planIn(planOfPrice(sub.items?.data?.[0]?.price), lang) || planIn('journal', lang);
  const endIso = new Date(sub.trial_end * 1000).toISOString();
  const mail = buildTrialEmail({ planName: plan.name, price: plan.price, endIso, link: base + (lang === 'en' ? '/en/abo' : '/abo'), lang });
  const { id } = await sendMail({ to, ...mail, from: ABO_FROM, tag: 'trial', idempotencyKey: `trial-${sub.id}-${sub.trial_end}`, budgetMs: 6000 });
  await logMail({ email: to, kind: 'trial', resend_id: id, status: 'sent' });
  return true;
}
