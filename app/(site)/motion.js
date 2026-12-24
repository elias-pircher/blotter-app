'use client';
// Landing page motion. One light (a small WebGL shader behind the page), smooth scrolling on desktop, and a few
// scroll scenes driven by GSAP ScrollTrigger: the hero's drawing lays itself together, the ledger lights the row at
// the reading line, the journal turns its pages, the closing line draws itself. Everything else stays still.
import { useEffect, useRef } from 'react';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import Lenis from 'lenis';

const reduced = () => typeof matchMedia === 'function' && matchMedia('(prefers-reduced-motion: reduce)').matches;
const finePointer = () => typeof matchMedia === 'function' && matchMedia('(hover: hover) and (pointer: fine)').matches;
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const smooth = (t) => t * t * (3 - 2 * t);

/* ---------------------------------------------------------------- the light
   Night blue ground, a key light from the upper right in signal blue, a low fill in steel from the lower left,
   haze drifting through it, a little dust in the beam and a fine grain. u_int raises or lowers the whole light. */
const FRAG = `
precision mediump float;
uniform vec2 u_res; uniform float u_time; uniform vec2 u_mouse; uniform float u_int; uniform float u_scroll;
float hash(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float noise(vec2 p){ vec2 i = floor(p), f = fract(p); vec2 u = f * f * (3.0 - 2.0 * f);
  return mix(mix(hash(i), hash(i + vec2(1.0, 0.0)), u.x), mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), u.x), u.y); }
float fbm(vec2 p){ float v = 0.0, a = 0.5; for (int i = 0; i < 4; i++) { v += a * noise(p); p *= 2.03; a *= 0.5; } return v; }
void main(){
  vec2 uv = gl_FragCoord.xy / u_res; float asp = u_res.x / u_res.y;
  vec2 p = vec2(uv.x * asp, uv.y);
  vec3 night = vec3(0.0235, 0.0706, 0.1333);
  vec3 signal = vec3(0.267, 0.467, 0.580);
  vec3 steel = vec3(0.176, 0.357, 0.459);
  vec2 key = vec2(asp * (0.80 + u_mouse.x * 0.04), 1.08 + u_mouse.y * 0.03 + u_scroll * 0.15);
  float d = length((p - key) * vec2(0.85, 1.0));
  float beam = exp(-d * d * 1.25);
  vec2 fillp = vec2(asp * 0.06, -0.15);
  float fill = exp(-pow(length(p - fillp), 2.0) * 2.2);
  float t = u_time * 0.018;
  float haze = fbm(p * 1.6 + vec2(t, -t * 0.6)) * 0.7 + fbm(p * 3.4 - vec2(t * 1.4, t)) * 0.3;
  vec3 col = night;
  col += signal * beam * (0.46 + 0.34 * haze) * u_int;
  col += steel * fill * (0.20 + 0.16 * haze) * u_int;
  // dust: a few motes drifting slowly, visible only inside the beam
  vec2 g = p * 46.0 + vec2(u_time * 0.12, u_time * 0.05);
  vec2 cell = floor(g), fr = fract(g) - 0.5;
  float h = hash(cell);
  vec2 off = vec2(hash(cell + 3.1), hash(cell + 7.7)) - 0.5;
  float mote = smoothstep(0.06, 0.0, length(fr - off * 0.7)) * step(0.965, h);
  col += vec3(0.75, 0.85, 0.92) * mote * beam * 0.55 * (0.6 + 0.4 * sin(u_time * 0.8 + h * 30.0)) * u_int;
  // grain
  col += (hash(gl_FragCoord.xy + fract(u_time) * 91.0) - 0.5) * 0.018;
  // a soft vignette keeps the edges quiet
  col *= 1.0 - 0.28 * pow(length(uv - 0.5) * 1.25, 2.0);
  gl_FragColor = vec4(col, 1.0);
}`;
const VERT = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.0,1.0);}';

function startLight(canvas, state, reduce) {
  let gl = null;
  try { gl = canvas.getContext('webgl', { antialias: false, alpha: false, depth: false, powerPreference: 'low-power', preserveDrawingBuffer: false }); } catch {}
  if (!gl) { document.documentElement.classList.add('no-gl'); return () => {}; }
  const sh = (type, src) => { const o = gl.createShader(type); gl.shaderSource(o, src); gl.compileShader(o); return gl.getShaderParameter(o, gl.COMPILE_STATUS) ? o : null; };
  const vs = sh(gl.VERTEX_SHADER, VERT), fs = sh(gl.FRAGMENT_SHADER, FRAG);
  if (!vs || !fs) { document.documentElement.classList.add('no-gl'); return () => {}; }
  const pr = gl.createProgram(); gl.attachShader(pr, vs); gl.attachShader(pr, fs); gl.linkProgram(pr);
  if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) { document.documentElement.classList.add('no-gl'); return () => {}; }
  gl.useProgram(pr);
  const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const loc = gl.getAttribLocation(pr, 'a'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
  const U = (n) => gl.getUniformLocation(pr, n);
  const uRes = U('u_res'), uTime = U('u_time'), uMouse = U('u_mouse'), uInt = U('u_int'), uScroll = U('u_scroll');
  const small = !finePointer();
  // the light is soft, so it is drawn at a fraction of the screen's pixels and scaled up
  const scale = small ? 0.34 : 0.5;
  const size = () => {
    const w = Math.max(1, Math.round(innerWidth * scale)), h = Math.max(1, Math.round(innerHeight * scale));
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; gl.viewport(0, 0, w, h); }
  };
  size();
  let raf = 0, t0 = performance.now(), last = 0, mx = 0, my = 0, it = state.int;
  const frame = (now) => {
    raf = requestAnimationFrame(frame);
    if (small && now - last < 32) return;           // phones: about 30 frames a second is plenty for a drift
    last = now;
    mx += (state.mx - mx) * 0.04; my += (state.my - my) * 0.04; it += (state.int - it) * 0.06;
    gl.uniform2f(uRes, canvas.width, canvas.height);
    gl.uniform1f(uTime, (now - t0) / 1000);
    gl.uniform2f(uMouse, mx, my);
    gl.uniform1f(uInt, it);
    gl.uniform1f(uScroll, state.scroll);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  };
  const once = () => { gl.uniform2f(uRes, canvas.width, canvas.height); gl.uniform1f(uTime, 12); gl.uniform2f(uMouse, 0, 0); gl.uniform1f(uInt, state.int); gl.uniform1f(uScroll, 0); gl.drawArrays(gl.TRIANGLES, 0, 3); };
  const onResize = () => { size(); if (reduce) once(); };
  const onVis = () => { if (document.hidden) { cancelAnimationFrame(raf); raf = 0; } else if (!reduce && !raf) raf = requestAnimationFrame(frame); };
  addEventListener('resize', onResize);
  document.addEventListener('visibilitychange', onVis);
  if (reduce) once(); else raf = requestAnimationFrame(frame);
  return () => { cancelAnimationFrame(raf); removeEventListener('resize', onResize); document.removeEventListener('visibilitychange', onVis); };
}

export function Scenes() {
  useEffect(() => {
    const reduce = reduced(), fine = finePointer();
    const root = document.documentElement;
    const nav = document.querySelector('.nav');
    const light = { mx: 0, my: 0, int: 1, scroll: 0 };
    const stopLight = startLight(document.querySelector('.light'), light, reduce);
    const cleanups = [stopLight];

    gsap.registerPlugin(ScrollTrigger);

    // smooth scrolling where there is a mouse or trackpad; touch keeps the phone's own scrolling
    let lenis = null;
    if (fine && !reduce) {
      lenis = new Lenis({ duration: 1.05, easing: (t) => 1 - Math.pow(1 - t, 3.2), wheelMultiplier: 1 });
      lenis.on('scroll', ScrollTrigger.update);
      const raf = (time) => lenis.raf(time * 1000);
      gsap.ticker.add(raf); gsap.ticker.lagSmoothing(0);
      cleanups.push(() => { gsap.ticker.remove(raf); lenis.destroy(); });
    }

    // links to a section of this page (the menu, "/#preis", "#warteliste"): one smooth scroll that lands under the header.
    // Left to themselves, the browser's own jump and the smooth scrolling ran at the same time and overshot.
    // The distance to the header comes from scroll-padding-top in the CSS (Lenis and scrollIntoView both use it).
    const onAnchor = (e) => {
      if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      const a = e.target instanceof Element ? e.target.closest('a[href*="#"]') : null;
      if (!a) return;
      const url = new URL(a.href, location.href);
      if (url.origin !== location.origin || url.pathname !== location.pathname || url.hash.length < 2) return;
      const el = document.getElementById(decodeURIComponent(url.hash.slice(1)));
      if (!el) return;
      e.preventDefault();
      // measured from the real scroll position, so the jump lands right even if the smooth scrolling lost track of it
      const pad = parseFloat(getComputedStyle(root).scrollPaddingTop) || 0;
      const y = Math.round(el.getBoundingClientRect().top + scrollY - pad);
      if (lenis) lenis.scrollTo(y, { duration: 1.1 });
      else el.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
      if (location.hash !== url.hash) history.pushState(null, '', url.hash);
    };
    document.addEventListener('click', onAnchor);
    cleanups.push(() => document.removeEventListener('click', onAnchor));

    const onScroll = () => { if (nav) nav.classList.toggle('is-scrolled', scrollY > 8); };
    onScroll(); addEventListener('scroll', onScroll, { passive: true });
    cleanups.push(() => removeEventListener('scroll', onScroll));

    const inst = document.querySelector('.inst');
    const heroCopy = document.querySelector('.hero-copy');
    const ctx = gsap.context(() => {
      // 3 · the journal: the step at the middle of the screen chooses the picture.
      // Also with reduced motion: this is where you are on the page, not an animation (the CSS drops the fades).
      const show = document.querySelector('.show');
      if (show) {
        show.dataset.active = '0';
        gsap.utils.toArray('.step').forEach((el, i, all) => {
          ScrollTrigger.create({
            trigger: el, start: 'top 58%', end: 'bottom 58%',
            onToggle: (self) => { if (self.isActive) { show.dataset.active = String(i); all.forEach((s, k) => s.classList.toggle('on', k === i)); } },
          });
        });
        gsap.utils.toArray('.step')[0]?.classList.add('on');
      }

      if (reduce) {
        document.querySelectorAll('.creed-l').forEach((el) => el.classList.add('in'));
        return;
      }

      // 1 · the drawing lays itself together as the hero leaves
      if (inst) {
        gsap.timeline({ scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: 0.6 } })
          .to(inst, { '--x': 0, '--rx': '0deg', '--rz': '0deg', '--lift': '-6em', '--sc': 1.04, ease: 'power1.inOut' }, 0)
          .to(heroCopy, { y: -70, opacity: 0, ease: 'power1.in' }, 0);
      }

      // the light: full in the hero and at the close, lower while you read
      ScrollTrigger.create({
        start: 0, end: 'max',
        onUpdate: (self) => {
          const vh = innerHeight, y = scrollY;
          const end = document.querySelector('.end'), et = end ? end.getBoundingClientRect().top : 1e9;
          const heroOut = clamp(y / (vh * 0.9), 0, 1);
          const endIn = clamp(1 - (et - vh * 0.2) / (vh * 0.9), 0, 1);
          light.int = 1 - heroOut * 0.55 + endIn * 0.7;
          light.scroll = self.progress;
        },
      });

      // 2 · the ledger: the row at the reading line lights in its colour
      const rows = gsap.utils.toArray('.lg');
      if (rows.length) {
        const setRows = () => {
          const line = innerHeight * 0.55, span = innerHeight * 0.34;
          rows.forEach((el) => {
            const r = el.getBoundingClientRect(), c = r.top + r.height * 0.55;
            el.style.setProperty('--on', smooth(clamp(1 - Math.abs(c - line) / span, 0, 1)).toFixed(3));
          });
        };
        ScrollTrigger.create({ trigger: '.ledger', start: 'top bottom', end: 'bottom top', onUpdate: setRows, onRefresh: setRows });
      }
      gsap.utils.toArray('.creed-l').forEach((el) => {
        ScrollTrigger.create({ trigger: el, start: 'top 82%', once: true, onEnter: () => el.classList.add('in') });
      });

      // 5 · the two account objects drift against each other
      const pv = document.querySelector('.prop-vis');
      if (pv) gsap.fromTo(pv, { '--p': 0 }, { '--p': 1, ease: 'none', scrollTrigger: { trigger: pv, start: 'top bottom', end: 'bottom top', scrub: 0.8 } });

      // 9 · the closing line draws itself
      const end = document.querySelector('.end');
      if (end) gsap.fromTo(end, { '--draw': 0 }, { '--draw': 1, ease: 'power1.out', scrollTrigger: { trigger: end, start: 'top 85%', end: 'center 50%', scrub: 0.8 } });
    });
    cleanups.push(() => ctx.revert());

    // the drawing follows the pointer a little; on touch it breathes on its own
    if (inst && !reduce) {
      let tx = 0, ty = 0, cx = 0, cy = 0, raf = 0, t0 = performance.now(), live = true;
      const onMove = (e) => { tx = (e.clientX / innerWidth - 0.5); ty = (e.clientY / innerHeight - 0.5); light.mx = tx; light.my = -ty; };
      const loop = (now) => {
        raf = requestAnimationFrame(loop);
        const idle = fine ? 0 : 1, s = (now - t0) / 1000;
        const ax = fine ? tx : Math.sin(s * 0.35) * 0.35, ay = fine ? ty : Math.cos(s * 0.27) * 0.25;
        cx += (ax - cx) * 0.06; cy += (ay - cy) * 0.06;
        if (!live) return;
        inst.style.setProperty('--mx', (cx * 7 * (1 - idle * 0.4)).toFixed(3) + 'deg');
        inst.style.setProperty('--my', (-cy * 6).toFixed(3) + 'deg');
      };
      const io = new IntersectionObserver(([e]) => { live = e.isIntersecting; }, { rootMargin: '100px' });
      io.observe(inst);
      if (fine) addEventListener('pointermove', onMove, { passive: true });
      raf = requestAnimationFrame(loop);
      cleanups.push(() => { cancelAnimationFrame(raf); io.disconnect(); removeEventListener('pointermove', onMove); });
    }

    // the main buttons lean toward the pointer
    if (fine && !reduce) {
      document.querySelectorAll('[data-magnet]').forEach((el) => {
        const xTo = gsap.quickTo(el, 'x', { duration: 0.6, ease: 'power3.out' }), yTo = gsap.quickTo(el, 'y', { duration: 0.6, ease: 'power3.out' });
        const move = (e) => { const r = el.getBoundingClientRect(); xTo((e.clientX - (r.left + r.width / 2)) * 0.18); yTo((e.clientY - (r.top + r.height / 2)) * 0.28); };
        const leave = () => { xTo(0); yTo(0); };
        el.addEventListener('pointermove', move); el.addEventListener('pointerleave', leave);
        cleanups.push(() => { el.removeEventListener('pointermove', move); el.removeEventListener('pointerleave', leave); });
      });
    }

    // images and fonts change heights; measure again once they are in
    const refresh = () => ScrollTrigger.refresh();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(refresh);
    addEventListener('load', refresh);
    cleanups.push(() => removeEventListener('load', refresh));

    return () => cleanups.forEach((f) => { try { f(); } catch {} });
  }, []);
  return null;
}

/* ---------------------------------------------------------------- backtesting replay
   48 five-minute candles of the Nasdaq 100. 26 stand at the start; scrolling plays the rest:
   a long entry at candle 30, a dip toward the stop, then the run into the target at candle 45. */
const N = 48, START = 26, ENTRY_I = 30, HIT_I = 45, PLOT_W = 700, STEP = PLOT_W / N, BODY = 8;
function rng(seed) { return () => { seed |= 0; seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
const PATH = [[0, 262], [6, 244], [11, 268], [16, 250], [21, 236], [25, 246], [29, 238], [31, 250], [34, 266], [36, 258], [39, 222], [42, 178], [45, 136], [47, 126]];
const target = (i) => { for (let k = 1; k < PATH.length; k++) { const [a, ya] = PATH[k - 1], [b, yb] = PATH[k]; if (i <= b) return ya + (yb - ya) * (i - a) / (b - a); } return PATH[PATH.length - 1][1]; };
const C = (() => {
  const r = rng(11), out = [];
  let prev = 258;
  for (let i = 0; i < N; i++) {
    const o = prev + (r() - 0.5) * 2;
    const c = target(i) + (r() - 0.5) * 16;
    const h = Math.min(o, c) - 2 - r() * 9, l = Math.max(o, c) + 2 + r() * 9;
    out.push({ o, c, h, l }); prev = c;
  }
  return out;
})();
const EN = C[ENTRY_I].o, SL = EN + 36, TP = EN - 86;           // y grows downward: the stop sits below, the target above
for (let i = ENTRY_I; i < HIT_I; i++) { C[i].h = Math.max(C[i].h, TP + 4); C[i].l = Math.min(C[i].l, SL - 4); C[i].c = clamp(C[i].c, TP + 6, SL - 6); C[i].o = clamp(C[i].o, TP + 6, SL - 6); }
C[HIT_I].h = TP - 5; C[HIT_I].c = Math.min(C[HIT_I].c, TP + 4);
const RR = (SL - EN) ? (EN - TP) / (SL - EN) : 0;
const price = (y) => 21600 - y * 0.5;
// numbers formatted by hand, so the server and every browser write exactly the same text
const num = (v, dec, en) => { const [i, f] = Math.abs(v).toFixed(dec).split('.'); return (v < 0 ? '−' : '') + i.replace(/\B(?=(\d{3})+(?!\d))/g, en ? ',' : '.') + (f ? (en ? '.' : ',') + f : ''); };
const fmtP = (y, en) => num(Math.round(price(y) * 4) / 4, 2, en);
const fmtR = (r, en) => (r > 0 ? '+' : '') + num(r, 1, en) + ' R';
// the replay's words in both languages
const RT = {
  de: { hit: 'Geschlossen im Take Profit', open: 'Long offen', wait: 'Warte auf dein Setup', day: 'Do 16. Okt, ', stop: 'Stop', target: 'Ziel', sum: 'Summe', list: 'Trades dieser Session', hint: 'Scroll weiter, der Markt läuft Kerze für Kerze.',
    aria: 'Backtesting in Blotter: Der Nasdaq 100 läuft Kerze für Kerze, ein Long-Trade wird eröffnet und schließt im Take Profit mit plus 2,4 R. Die Statistik der Session steigt danach auf 14 Trades, 64 Prozent Win-Rate und plus 12 R.' },
  en: { hit: 'Closed at take profit', open: 'Long open', wait: 'Waiting for your setup', day: 'Thu 16 Oct, ', stop: 'Stop', target: 'Target', sum: 'Total', list: 'Trades this session', hint: 'Keep scrolling, the market plays candle by candle.',
    aria: 'Backtesting in Blotter: the Nasdaq 100 plays candle by candle, a long trade opens and closes at take profit with plus 2.4 R. The session stats then rise to 14 trades, a 64 percent win rate and plus 12 R.' },
};
const timeOf = (i) => { const m = 14 * 60 + i * 5; return String(Math.floor(m / 60)).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0'); };
const cx = (i) => i * STEP + STEP / 2;
const Y0 = 95, YH = 210;
const pY = (y) => ((y - Y0) / YH * 100).toFixed(2) + '%', pX = (x) => (x / 760 * 100).toFixed(2) + '%';
const AXIS = [120, 200, 300];
// the session's earlier trades, then this one
// 13 earlier trades: 8 in the target, 5 stopped out, +9,6 R together
const PREV = [1.2, -1, 2.4, -1, 2.4, 1.4, -1, 2.0, -1, 1.8, 2.4, -1, 1.0];
const EQ0 = PREV.reduce((a, r) => a.concat(Math.round((a[a.length - 1] + r) * 10) / 10), [0]);
const EQ1 = EQ0.concat(Math.round((EQ0[EQ0.length - 1] + RR) * 10) / 10);
const spark = (pts, n) => pts.map((v, i) => `${(i / (n - 1) * 200).toFixed(1)},${(52 - v / 12.5 * 46).toFixed(1)}`).join(' ');

export function Replay({ lang = 'de' }) {
  const ref = useRef(null);
  const en = lang === 'en', T = RT[en ? 'en' : 'de'];
  useEffect(() => {
    const root = ref.current; if (!root) return;
    const stick = root.querySelector('.rp-stick'), win = root.querySelector('.rp-win');
    const g = [...root.querySelectorAll('.rp-c')];
    const pos = root.querySelector('.rp-pos'), zTp = root.querySelector('.rp-ztp'), zSl = root.querySelector('.rp-zsl');
    const lines = [...root.querySelectorAll('.rp-pl')];
    const q = (s) => root.querySelector(s);
    const live = q('.rp-live'), state = q('.rp-state'), time = q('.rp-hm'), bar = q('.rp-bar i'), hint = q('.rp-hint');
    const reduce = reduced();
    let last = -1, raf = 0;
    const draw = (p) => {
      const r = START + p * (N - START);               // candles shown, the last one still forming
      const k = Math.min(N - 1, Math.floor(r)), f = r >= N ? 1 : r - k;
      if (Math.abs(r - last) < 0.002) return; last = r;
      for (let i = 0; i < N; i++) {
        const el = g[i], d = C[i];
        if (i < k || (i === k && f > 0.02) || r >= N) {
          el.style.opacity = '1';
          const ff = i < k || r >= N ? 1 : f, e = 1 - (1 - ff) ** 2;
          const c = d.o + (d.c - d.o) * e;
          const hi = Math.min(d.o, c, d.o + (d.h - d.o) * Math.min(1, e * 1.3)), lo = Math.max(d.o, c, d.o + (d.l - d.o) * Math.min(1, e * 1.6));
          const up = c <= d.o, b = el.firstChild, w = el.lastChild;
          el.setAttribute('class', 'rp-c ' + (up ? 'up' : 'dn'));
          w.setAttribute('y1', hi.toFixed(1)); w.setAttribute('y2', lo.toFixed(1));
          b.setAttribute('y', Math.min(d.o, c).toFixed(1)); b.setAttribute('height', Math.max(1.2, Math.abs(c - d.o)).toFixed(1));
        } else el.style.opacity = '0';
      }
      // the position: placed at candle 30, closed in the target at candle 45
      const placed = r >= ENTRY_I + 0.15, hit = r >= HIT_I + 0.55;
      pos.classList.toggle('on', placed); root.classList.toggle('is-placed', placed); root.classList.toggle('is-hit', hit); root.classList.toggle('is-open', placed && !hit);
      const xEnd = hit ? cx(HIT_I) + STEP / 2 : Math.max(cx(ENTRY_I), cx(k) + STEP / 2);
      const w = Math.max(0, xEnd - cx(ENTRY_I) + STEP / 2);
      zTp.setAttribute('width', w.toFixed(1)); zSl.setAttribute('width', w.toFixed(1));
      lines.forEach((l) => l.setAttribute('x2', (cx(ENTRY_I) - STEP / 2 + w).toFixed(1)));
      const cur = C[k], cNow = cur.o + (cur.c - cur.o) * (1 - (1 - (r >= N ? 1 : f)) ** 2);
      const rNow = hit ? RR : placed ? (EN - cNow) / (SL - EN) : 0;
      live.textContent = placed ? fmtR(Math.round(rNow * 10) / 10, en) : '–';
      live.className = 'rp-live ' + (!placed ? '' : rNow > 0.05 ? 'pos' : rNow < -0.05 ? 'neg' : '');
      state.textContent = hit ? T.hit : placed ? T.open : T.wait;
      time.textContent = timeOf(k);
      bar.style.transform = `scaleX(${(0.18 + p * 0.82).toFixed(4)})`;
      if (hint) hint.classList.toggle('gone', p > 0.04);
    };
    const tick = () => {
      raf = 0;
      if (reduce || getComputedStyle(stick).position !== 'sticky') { draw(1); return; }
      const tr = root.getBoundingClientRect(), top = parseFloat(getComputedStyle(stick).top) || 0;
      const span = tr.height - stick.offsetHeight;
      draw(clamp((top - tr.top) / Math.max(1, span) * 1.12 - 0.04, 0, 1));
    };
    const on = () => { if (!raf) raf = requestAnimationFrame(tick); };
    tick();
    win.classList.add('ready');
    addEventListener('scroll', on, { passive: true });
    addEventListener('resize', on);
    return () => { removeEventListener('scroll', on); removeEventListener('resize', on); if (raf) cancelAnimationFrame(raf); };
  }, []);

  const yEN = EN.toFixed(1), xEN = (cx(ENTRY_I) - STEP / 2).toFixed(1);
  return (
    <div className="rp-track" ref={ref}>
      <div className="rp-stick">
        <div className="wrap">
          <div className="rp-win" role="img" aria-label={T.aria}>
            <div className="rp-top" aria-hidden="true">
              <span className="rp-tag">NQ</span><b>Nasdaq 100</b>
              <span className="rp-tfs"><i>1m</i><i className="on">5m</i><i>15m</i><i>1h</i><i>4h</i></span>
              <span className="rp-sp" />
              <span className="rp-time"><span className="rp-day">{T.day}</span><span className="rp-hm">{timeOf(START - 1)}</span></span>
            </div>
            <div className="rp-main" aria-hidden="true">
              <div className="rp-chart">
                <div className="rp-plot">
                  <svg viewBox={`0 ${Y0} 760 ${YH}`} preserveAspectRatio="none">
                    {AXIS.map((y) => <line key={y} className="rp-grid" x1="0" x2={PLOT_W} y1={y} y2={y} />)}
                    <g className="rp-pos">
                      <rect className="rp-ztp" x={xEN} y={TP.toFixed(1)} width="0" height={(EN - TP).toFixed(1)} />
                      <rect className="rp-zsl" x={xEN} y={yEN} width="0" height={(SL - EN).toFixed(1)} />
                      <line className="rp-pl tp" x1={xEN} x2={xEN} y1={TP.toFixed(1)} y2={TP.toFixed(1)} />
                      <line className="rp-pl en" x1={xEN} x2={xEN} y1={yEN} y2={yEN} />
                      <line className="rp-pl sl" x1={xEN} x2={xEN} y1={SL.toFixed(1)} y2={SL.toFixed(1)} />
                    </g>
                    {C.map((d, i) => (
                      <g key={i} className={'rp-c ' + (d.c <= d.o ? 'up' : 'dn')} style={{ opacity: i < START ? 1 : 0 }}>
                        <rect x={(cx(i) - BODY / 2).toFixed(1)} y={Math.min(d.o, d.c).toFixed(1)} width={BODY} height={Math.max(1.2, Math.abs(d.c - d.o)).toFixed(1)} rx="1" />
                        <line x1={cx(i).toFixed(1)} x2={cx(i).toFixed(1)} y1={d.h.toFixed(1)} y2={d.l.toFixed(1)} />
                      </g>
                    ))}
                  </svg>
                  <div className="rp-ov">
                    {AXIS.map((y) => <span key={y} className="rp-ax" style={{ top: pY(y) }}>{fmtP(y, en)}</span>)}
                    <span className="rp-tg tp" style={{ top: pY(TP) }}>TP</span>
                    <span className="rp-tg en" style={{ top: pY(EN) }}>Entry</span>
                    <span className="rp-tg sl" style={{ top: pY(SL) }}>SL</span>
                    <span className="rp-mk" style={{ left: pX(cx(ENTRY_I)), top: pY(C[ENTRY_I].l + 10) }}>Long</span>
                    <span className="rp-won" style={{ left: pX((cx(ENTRY_I) + cx(HIT_I)) / 2), top: pY(TP + 12) }}>{fmtR(Math.round(RR * 10) / 10, en)}</span>
                  </div>
                </div>
              </div>
              <div className="rp-side">
                <div className="rp-card">
                  <div className="rp-ch"><span className="rp-long">Long</span><span className="rp-state">{T.wait}</span></div>
                  <b className="rp-live">–</b>
                  <div className="rp-lv">
                    <span><small>Entry</small>{fmtP(EN, en)}</span><span><small>{T.stop}</small>{fmtP(SL, en)}</span><span><small>{T.target}</small>{fmtP(TP, en)}</span>
                  </div>
                </div>
                <div className="rp-card rp-stats">
                  <div className="rp-sg">
                    <span><small>Trades</small><b><i className="a">13</i><i className="b">14</i></b></span>
                    <span><small>Win-Rate</small><b><i className="a">62 %</i><i className="b">64 %</i></b></span>
                    <span className="pos"><small>{T.sum}</small><b><i className="a">{en ? '+9.6 R' : '+9,6 R'}</i><i className="b">{en ? '+12.0 R' : '+12,0 R'}</i></b></span>
                  </div>
                  <svg className="rp-eq" viewBox="0 0 200 56" preserveAspectRatio="none">
                    <polyline className="b" points={spark(EQ1, EQ1.length)} />
                    <polyline className="a" points={spark(EQ0, EQ1.length)} />
                  </svg>
                </div>
                <div className="rp-card rp-list">
                  <small className="rp-lh">{T.list}</small>
                  <ul>
                    <li className="new"><span className="rp-res tp">TP</span><span className="rp-tn">#14 Long</span><b className="pos">{fmtR(Math.round(RR * 10) / 10, en)}</b></li>
                    {PREV.slice(-3).reverse().map((r, i) => (
                      <li key={i}><span className={'rp-res ' + (r > 0 ? 'tp' : 'sl')}>{r > 0 ? 'TP' : 'SL'}</span><span className="rp-tn">#{13 - i} {i === 1 ? 'Short' : 'Long'}</span><b className={r > 0 ? 'pos' : 'neg'}>{fmtR(r, en)}</b></li>
                    ))}
                  </ul>
                </div>
              </div>
            </div>
            <div className="rp-ctrl" aria-hidden="true">
              <span className="rp-play"><svg viewBox="0 0 24 24" width="14" height="14"><path d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z" fill="currentColor" /></svg></span>
              <span className="rp-speed"><i>1×</i><i>2×</i><i className="on">5×</i><i>10×</i></span>
              <span className="rp-bar"><i /></span>
            </div>
          </div>
          <p className="rp-hint">{T.hint}</p>
        </div>
      </div>
    </div>
  );
}
