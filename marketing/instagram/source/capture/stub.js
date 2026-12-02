// In-memory stand-in for the Supabase backend, so the real journal runs locally with sample data.
(function () {
  const D = window.SAMPLE;
  const store = {};
  for (const k of ['trades', 'learnings', 'outlooks', 'backtests', 'accounts']) store[k] = new Map((D[k] || []).map(x => [x.id, x]));
  store.settings = new Map([['app', D.settings]]);
  const listeners = {};
  const meta = { fromCache: false, hasPendingWrites: false };
  const emit = k => (listeners[k] || new Set()).forEach(fn => fn());
  function docRef(kind, id) {
    return {
      id,
      async set(body) { store[kind].set(id, JSON.parse(JSON.stringify(body))); emit(kind); },
      async delete() { store[kind].delete(id); emit(kind); },
      onSnapshot(next) {
        const fire = () => { const d = store[kind].get(id); next({ id, exists: d !== undefined, data: () => d, metadata: meta }); };
        (listeners[kind] ||= new Set()).add(fire); setTimeout(fire, 0); return () => listeners[kind].delete(fire);
      },
    };
  }
  const db = {
    collection(kind) {
      return {
        doc: id => docRef(kind, id),
        onSnapshot(next) {
          const fire = () => { const docs = [...store[kind]].map(([id, d]) => ({ id, exists: true, data: () => d, metadata: meta })); next({ docs, size: docs.length, empty: !docs.length, metadata: meta }); };
          (listeners[kind] ||= new Set()).add(fire); setTimeout(fire, 0); return () => listeners[kind].delete(fire);
        },
      };
    },
    doc(path) { const [k, id] = String(path).split('/'); return docRef(k, id); },
  };
  const blobs = new Map();
  const assets = {
    async upload(blob) { const id = 'up-' + Math.random().toString(36).slice(2) + '.png'; blobs.set(id, URL.createObjectURL(blob)); return { id, url: blobs.get(id), sizeBytes: blob.size, contentType: blob.type }; },
    async delete() { return { deleted: true }; },
  };
  const mdStore = new Map();
  const md = {
    async put(p, blob) { mdStore.set(p, await blob.arrayBuffer()); },
    async get(p) { return mdStore.get(p) || null; },
    async remove(ps) { ps.forEach(p => mdStore.delete(p)); },
  };
  window.BlotterBackend = {
    email: 'sample@blotterjournal.com', friend: false, plan: 'pro', canBacktest: true, canProp: true,
    trialEnd: null, trialUntil: '', trialCanceled: false,
    async use(n) { return n === 'db' ? db : n === 'assets' ? assets : n === 'marketdata' ? md : null; },
    imgSrc(ref) { return blobs.get(ref) || '/img/' + ref; },
    async portal() {}, async support() { return { ok: true }; }, async logout() {},
  };
})();
