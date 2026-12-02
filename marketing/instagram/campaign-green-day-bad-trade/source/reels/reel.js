// Tiny timeline helpers for the reels. Every reel page defines SCENES and render(t); reels.py films it frame by frame.
const E = id => document.getElementById(id);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const prog = (t, a, b) => clamp((t - a) / (b - a));
const out = x => 1 - Math.pow(1 - x, 3);

// fade and lift in at a, out at z (optional)
function enter(id, t, a, z = 1e9, dy = 40, dur = 0.35) {
  const el = E(id);
  const kin = out(prog(t, a, a + dur));
  const kout = 1 - prog(t, z - 0.3, z);
  el.style.opacity = Math.min(kin, kout);
  el.style.transform = `translateY(${(1 - kin) * dy}px)`;
}

// a stamp that lands: big and rotated, then settles
function stampIn(id, t, a, z = 1e9) {
  const el = E(id);
  const k = prog(t, a, a + 0.22);
  const kout = 1 - prog(t, z - 0.3, z);
  el.style.opacity = t < a ? 0 : Math.min(1, kout);
  const s = 1.7 - 0.7 * out(k);
  el.style.transform = `rotate(${-3 - 6 * (1 - out(k))}deg) scale(${s})`;
}

// count a number from..to between a and b
function count(id, t, a, b, from, to, fmt) {
  E(id).textContent = fmt(from + (to - from) * out(prog(t, a, b)));
}

const R = v => (v > 0.0001 ? '+' : v < -0.0001 ? '−' : '') + Math.abs(v).toFixed(1) + 'R';

// slide an element horizontally or vertically between two positions
function slide(id, t, a, b, x0, y0, x1, y1, z = 1e9) {
  const el = E(id);
  const k = out(prog(t, a, b));
  el.style.transform = `translate(${x0 + (x1 - x0) * k}px, ${y0 + (y1 - y0) * k}px)`;
  el.style.opacity = t < a ? 0 : 1 - prog(t, z - 0.3, z);
}

window.readyForFrames = document.fonts.ready.then(() => Promise.all(
  Array.from(document.images).map(i => i.complete ? 1 : new Promise(r => { i.onload = i.onerror = r; })))).then(() => true);
