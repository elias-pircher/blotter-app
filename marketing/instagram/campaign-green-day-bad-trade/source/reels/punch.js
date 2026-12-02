// Faster, punchier timeline helpers for the marketing reels (R5 to R7). Loaded after reel.js.
// Pages declare: SCENES (encode boundaries), SFX ([t, name]), BED ({bpm, drop, stop}) and render(t).

// hard cut in at a, out at z, with a short punch-in scale
function cut(id, t, a, z = 1e9, from = 1.12) {
  const el = E(id);
  const on = t >= a && t < z;
  el.style.opacity = on ? 1 : 0;
  const k = out(prog(t, a, a + 0.16));
  el.style.transform = `scale(${from + (1 - from) * k})`;
}

// words of an element pop in one after another; wrap each word in <span class="w">
function words(id, t, a, step = 0.11, z = 1e9) {
  const el = E(id);
  el.style.opacity = t >= a && t < z ? 1 : 0;
  el.querySelectorAll('.w').forEach((w, i) => {
    const k = prog(t, a + i * step, a + i * step + 0.14);
    w.style.opacity = k > 0 ? 1 : 0;
    w.style.transform = `translateY(${(1 - out(k)) * 26}px) scale(${1.25 - 0.25 * out(k)})`;
  });
}

// a stamp that lands with a small shake
function slam(id, t, a, z = 1e9) {
  const el = E(id);
  const k = prog(t, a, a + 0.18);
  el.style.opacity = t >= a && t < z ? 1 : 0;
  const s = 1.9 - 0.9 * out(k);
  const sh = t > a + 0.18 && t < a + 0.36 ? Math.sin((t - a) * 140) * 6 * (1 - prog(t, a + 0.18, a + 0.36)) : 0;
  el.style.transform = `translate(${sh}px, ${sh / 2}px) rotate(${-3 - 5 * (1 - out(k))}deg) scale(${s})`;
}

// a full-screen flash for pattern interrupts
function flash(id, t, a, dur = 0.1) {
  E(id).style.opacity = t >= a && t < a + dur ? 1 : 0;
}

// thin progress line, so people see how long it runs
function progress(t, total) {
  E('progress').style.width = (100 * clamp(t / total)) + '%';
}

// wrap words of every [data-words] element in spans once
document.querySelectorAll('[data-words]').forEach(el => {
  el.innerHTML = el.innerHTML.split(/(<br>)/).map(part => part === '<br>' ? part :
    part.split(' ').filter(Boolean).map(w => `<span class="w" style="display:inline-block;margin-right:.26em;will-change:transform">${w}</span>`).join('')).join('');
});
