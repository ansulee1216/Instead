// Instead: the working demo. Everything you enter is kept in this browser only.

// ---- what the app remembers ----
const KEY = 'instead-demo-1', DAY = 864e5;
const fresh = () => ({ on: false, out: false, goal: 'cut', limit: 7, limits: {}, spend: 35, why: '', remind: { h: 9, m: 0, a: 1, d: [1, 1, 1, 1, 1, 1, 1] }, start: 0, skip: 0, days: {}, gifts: {}, passed: {}, plan: 'free', asked: false });
let S = fresh();
try { S = { ...S, ...JSON.parse(localStorage.getItem(KEY) || globalThis.savedCopy || '{}') }; } catch (_) {}
const save = () => { const s = JSON.stringify(S); try { localStorage.setItem(KEY, s); } catch (_) {} native.keep(KEY, s); clearTimeout(save.t); save.t = setTimeout(book, 400); };
// Books the next two weeks of reminders, leaving out today once it's logged
const book = () => { const r = S.remind; native.remind(S.on && !S.out && r && r.d.some(Boolean) ? { h: r.h % 12 + (r.a ? 12 : 0), m: r.m, days: r.d, done: S.days[nowN()] != null } : null); };

// ---- days and weeks. Days count from the first day of the first week; weeks run Monday to Sunday ----
const WD = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];
const midnight = (t) => { const d = new Date(t); return Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()); };
const today = () => midnight(Date.now()) + S.skip * DAY;
const weekday = (t) => (new Date(t).getUTCDay() + 6) % 7;
const base = () => S.start - weekday(S.start) * DAY;
const nowN = () => Math.round((today() - base()) / DAY), startN = () => weekday(S.start), nowW = () => Math.floor(nowN() / 7);
const show = (t, o) => new Date(t).toLocaleDateString('en-US', { timeZone: 'UTC', ...o });
const dates = (w) => { const a = base() + w * 7 * DAY, b = a + 6 * DAY, m = (t) => show(t, { month: 'short', day: 'numeric' }); return m(a) + ' – ' + (show(a, { month: 'short' }) === show(b, { month: 'short' }) ? show(b, { day: 'numeric' }) : m(b)); };
const nextFirst = () => { const d = new Date(today()); return show(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 1, 1), { month: 'long', day: 'numeric' }); };

// ---- the rule: a day adds a drop while the week's total is at or under the limit, with or without a drink ----
const limitOf = (w) => S.limits[w] ?? (S.goal === 'quit' ? 0 : S.limit);
const sevenOf = (w) => [0, 1, 2, 3, 4, 5, 6].map((i) => w * 7 + i);
const counts = (n) => n >= startN() || S.pre; // days before joining count too, unless they were already over the limit
const joined = (n) => n >= startN();
const total = (w, upTo = 1e9) => sevenOf(w).reduce((a, n) => a + (counts(n) && n <= upTo ? S.days[n] || 0 : 0), 0);
const good = (n) => S.days[n] != null && (!counts(n) || total(Math.floor(n / 7), n) <= limitOf(Math.floor(n / 7)));
const fill = (w) => sevenOf(w).filter(good).length;
const marks = (w) => sevenOf(w).map((n) => S.days[n] == null ? 'o' : good(n) ? 'g' : 'd');
const logDay = (n, x) => { const w = Math.floor(n / 7); if (S.limits[w] == null) S.limits[w] = limitOf(w); S.days[n] = x; save(); };
const LITERS = { free: 55, plus: 412, impact: 962 }, PLAN = { free: 'Free', plus: 'Plus', impact: 'Impact' };
const given = () => Object.values(S.gifts).reduce((a, b) => a + b, 0);
const canGive = (w) => S.plan !== 'free' || w < 4;
const saved = () => { let s = 0; for (const k in S.days) if (joined(+k)) s += S.spend / 7 - S.days[k] * 7; return Math.max(0, Math.round(s)); };
const goodDays = () => Object.keys(S.days).filter((k) => good(+k)).length;
const commas = (n) => n.toLocaleString('en-US');
const plural = (n, one) => commas(n) + ' ' + one + (n === 1 ? '' : 's');

// Anyone who set up before those first days counted gets them counted now
if (S.on && S.pre === undefined) { S.pre = true; if (total(0) > limitOf(0)) S.pre = false; save(); }

// ---- moving between screens ----
const $ = (id) => document.getElementById(id);
const TABS = { Today: 'Today', Progress: 'Progress', AllWeeks: 'Progress', Week: 'Progress', You: 'You' };
const LIGHT = ['Craving', 'Water', 'LockScreen'];

let here = null, past = [], live = null, count = 0;
function go(name, params = {}, how = 'next') {
  if (here && how === 'next') past.push(here);
  if (how === 'fresh') past = [];
  here = { name, params };
  const old = live, box = document.createElement('div'), d = how === 'back' ? -26 : how === 'fresh' ? 0 : 26;
  box.className = 'screen' + (old ? ' in' : ''); box.tabIndex = -1; box.style.setProperty('--d', d + 'px');
  $('stage').append(box);
  const root = ReactDOM.createRoot(box), me = { box, root, screen: null };
  root.render(React.createElement(PAGES[name] || Screen, { key: ++count, name, params, ref: (r) => { if (r) me.screen = r; } }));
  live = me;
  if (old) { old.box.style.setProperty('--d', d + 'px'); old.box.className = 'screen out'; old.box.inert = true; setTimeout(() => { old.root.unmount(); old.box.remove(); }, 190); box.focus({ preventScroll: true }); }
  box.addEventListener('animationend', (e) => { if (e.target === box) box.className = 'screen'; });
  $('bar').style.color = LIGHT.includes(name) ? '#ffffff' : '#141b2b'; native.bar(LIGHT.includes(name));
  if (!framed) document.body.style.background = LIGHT.includes(name) ? '#0a52f0' : '#ffffff';
  tide(); tabs(TABS[name]);
}
function back() { const p = past.pop(); if (p) { here = null; go(p.name, p.params, 'back'); } else home(); }
function tabs(on) {
  $('tabs').classList.toggle('off', !on); if (!on) return;
  for (const b of $('tabs').querySelectorAll('button')) { const me = b.dataset.tab === on; if (me) { b.setAttribute('aria-current', 'page'); $('drop').style.left = b.offsetLeft + 'px'; $('drop').style.width = b.offsetWidth + 'px'; } else b.removeAttribute('aria-current'); }
}
// Where "today" takes you: a full orb to give, days to catch up on, the plans after week four, or the check-in
function home(how = 'fresh') {
  const w = nowW(), n = nowN();
  for (let k = Math.max(0, w - 2); k <= w; k++) if (fill(k) === 7 && !S.gifts[k] && !S.passed[k] && total(k) <= limitOf(k)) return go('GoodWeek', { w: k }, how);
  if (n > 0) for (let k = Math.max(0, w - 1); k <= w; k++) { const miss = sevenOf(k).filter((x) => x >= startN() && x < n && S.days[x] == null); if (miss.length) return go('CatchUp', { list: sevenOf(k).filter((x) => x >= miss[0] && x <= n && S.days[x] == null) }, how); }
  if (w >= 4 && S.plan === 'free' && !S.asked) return go('Paywall', {}, how);
  go('Today', {}, how);
}
let toastT = 0;
function toast(t) { $('toast').textContent = t; $('toast').classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => $('toast').classList.remove('on'), 2200); }

// True when today is all that's left to log
const canLogNow = () => { const n = nowN(), late = n > startN() && [...Array(n % 7).keys()].some((i) => n - 1 - i >= startN() && S.days[n - 1 - i] == null); return !late && !(nowW() >= 4 && S.plan === 'free' && !S.asked) && S.days[n] == null; };

// ---- skipping ahead, for the demo ----
const goodWeek = (w, from) => { let left = limitOf(w) - total(w); for (const n of sevenOf(w)) if (n >= from && n >= startN() && S.days[n] == null) { const x = left > 0 && n % 2 ? 1 : 0; left -= x; logDay(n, x); } };
const night = () => { if (S.remind && S.remind.d[weekday(today())]) go('LockScreen', {}, 'fresh'); else home(); };
function openSheet() {
  const w = nowW(), dow = nowN() % 7, list = [];
  list.push(['Tomorrow', () => { if (S.days[nowN()] == null) logDay(nowN(), 0); S.skip++; save(); night(); }]);
  if (dow < 6 && total(w) <= limitOf(w)) list.push(['The end of a good week', () => { goodWeek(w, 0); S.skip += 6 - dow; save(); home(); }]);
  if (dow < 4) list.push(['Miss three days, then catch up', () => { S.skip += 3; save(); night(); }]);
  if (w < 4) list.push(['Week five, after four good weeks', () => { for (let k = w; k < 4; k++) { if (total(k) > limitOf(k)) continue; goodWeek(k, 0); if (fill(k) === 7 && !S.gifts[k]) S.gifts[k] = LITERS[S.plan]; } S.skip += 28 - nowN(); save(); night(); }]);
  list.push(['Start over', () => { S = fresh(); save(); go('Main', {}, 'fresh'); }]);
  $('skips').replaceChildren(...list.map(([t, f]) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = t; b.onclick = () => { shut(); f(); }; return b; }));
  $('glass').classList.add('open'); $('skips').firstChild.focus({ preventScroll: true });
}
const shut = () => $('glass').classList.remove('open');
$('shade').onclick = shut; document.querySelector('.shut').onclick = shut;
addEventListener('keydown', (e) => { if (e.key === 'Escape') shut(); if (e.key === 'Tab') $('phone').classList.add('keys'); });
addEventListener('pointerdown', () => $('phone').classList.remove('keys')); // focus outlines only for people using a keyboard

// ---- the screens ----
const weekDots = (d, now) => WD.map((n, i) => ({ n: n.slice(0, 3), tick: d[i] === 'g', bg: d[i] === 'g' ? '#0a5cff' : d[i] === 'd' ? '#cfdcf2' : '#ffffff', edge: i === now ? '0 0 0 2.5px #ffffff, 0 0 0 4.5px #06245f' : d[i] === 'o' ? 'inset 0 0 0 1.5px #b9c5dc' : 'none', w: i === now ? 700 : 500, c: i === now ? '#06245f' : '#56607a' }));
const orbBits = (me) => ({ orbRef: me.orbRef, orbAlt: 'Orb, ' + me.state.fill + ' of 7 days full', still: ORBS[me.first ??= me.state.fill] });
const ofLimit = (w) => limitOf(w) ? total(w) + ' of ' + plural(limitOf(w), 'drink') + ' this week' : fill(w) === 7 ? 'A full week' : plural(7 - fill(w), 'good day') + ' to a full orb';
const PAGES = {};

PAGES.SignIn = class extends Screen {
  state = { ok: S.out, err: '' };
  enter() { if (!this.state.ok) return this.setState({ err: 'Please confirm that you’re 18 or older.' }); if (S.on) { S.out = false; save(); home(); } else go('Goal'); if (native.on) toast('Test version. Everything stays on this phone.'); }
  vals() { return { age: (e) => this.setState({ ok: e.target.checked, err: '' }), err: this.state.err }; }
};
const setup = (p) => ({ setup: !p.edit });
const done = (msg) => { save(); toast(msg); past = []; here = null; go('You', {}, 'back'); };
PAGES.Goal = class extends Screen { vals() { return setup(this.props.params); } };
PAGES.CutBack = class extends Screen {
  state = { mode: S.limit === 4 ? 'less' : S.limit === 7 ? 'mod' : 'cus', n: S.limit, k: 0, note: false };
  set(n, mode) { this.setState({ n, mode, k: this.state.k + 1 }); }
  vals() {
    const s = this.state, m = s.mode, n = s.n, i = n < 5 ? 0 : n < 10 ? 1 : n < 15 ? 2 : 3;
    const on = (k) => ({ [k + 'On']: m === k, [k + 'Bg']: m === k ? '#ffffff' : 'transparent', [k + 'C']: m === k ? '#0a4fe0' : '#4a5570', [k + 'Sh']: m === k ? '0 3px 10px rgba(20,70,170,.16)' : 'none' });
    return { ...setup(this.props.params), next: this.props.params.edit ? 'Save' : 'Continue', ...on('less'), ...on('mod'), ...on('cus'), n,
      less: () => this.set(4, 'less'), mod: () => this.set(7, 'mod'), cus: () => this.set(n, 'cus'),
      down: () => { if (n > 1) this.set(n - 1, 'cus'); }, up: () => { if (n < 40) this.set(n + 1, 'cus'); },
      face: ['😌', '😊', '😄', '😮'][i],
      line: ['Nice and light. Easy does it.', 'Moderate drinking, like a night out with friends.', 'Up for a proper long night with your buds? Or a few moderate drinks throughout the week?', 'Whoa, getting a little high up with the drinks? We could try cutting back over time!'][i],
      pop: s.k ? (s.k % 2 ? 'popA' : 'popB') : 'none', rise: s.k ? (i % 2 ? 'upA' : 'upB') : 'none', vis: m === 'cus' ? 'visible' : 'hidden', op: m === 'cus' ? 1 : 0, sc: m === 'cus' ? 'scale(1)' : 'scale(.9)',
      high: n > 14, note: s.note, open: () => this.setState({ note: true }), close: () => this.setState({ note: false }) };
  }
};
PAGES.Spend = class extends Screen {
  state = { n: S.spend };
  vals() { const n = this.state.n; return { ...setup(this.props.params), next: this.props.params.edit ? 'Save' : 'Next', money: '$' + n, down: () => this.setState({ n: Math.max(5, n - 5) }), up: () => this.setState({ n: Math.min(500, n + 5) }) }; }
};
PAGES.Why = class extends Screen {
  text = S.why;
  vals() { return { ...setup(this.props.params), next: this.props.params.edit ? 'Save' : 'Next', why: S.why, type: (e) => { this.text = e.target.value; } }; }
};
PAGES.Reminder = class extends Screen {
  state = S.remind || { h: 9, m: 0, a: 1, d: [1, 1, 1, 1, 1, 1, 1] };
  H = Array.from({ length: 84 }, (_, i) => String(i % 12 + 1)); M = Array.from({ length: 84 }, (_, i) => String(i % 12 * 5).padStart(2, '0'));
  turn = (el) => { const at = el.scrollTop / 44, k = el.querySelectorAll('div'); k.forEach((x, i) => { const g = i - at, a = Math.abs(g); if (a < 4) { x.style.transform = 'rotateX(' + (-g * 22).toFixed(1) + 'deg) scale(' + (1 - a * 0.05).toFixed(3) + ')'; x.style.color = a < 0.5 ? '#141b2b' : '#7a859d'; } }); return Math.max(0, Math.min(k.length - 1, Math.round(at))); };
  wheel = (i) => (el) => { if (el && !el.dataset.set) { el.dataset.set = 1; el.scrollTop = i * 44; this.turn(el); } };
  hRef = this.wheel(35 + this.state.h); mRef = this.wheel(36 + this.state.m / 5); aRef = this.wheel(this.state.a);
  vals() {
    const s = this.state, c = s.d.reduce((x, y) => x + y, 0), end = s.d.join('') === '0000011', on = WD.filter((_, i) => s.d[i]).map((x) => x.slice(0, 3));
    const lit = (k, v) => ({ [k + 'On']: v, [k + 'Bg']: v ? '#0a5cff' : '#eaf1fd', [k + 'C']: v ? '#ffffff' : '#141b2b' });
    return { ...setup(this.props.params), next: this.props.params.edit ? 'Save' : 'Turn on reminders', hRef: this.hRef, mRef: this.mRef, aRef: this.aRef, hList: this.H, mList: this.M, aList: ['AM', 'PM'],
      hScroll: (e) => { const v = this.turn(e.currentTarget) % 12 + 1; if (v !== s.h) { this.setState({ h: v }); native.tick(); } }, mScroll: (e) => { const v = this.turn(e.currentTarget) % 12 * 5; if (v !== s.m) { this.setState({ m: v }); native.tick(); } }, aScroll: (e) => { const v = this.turn(e.currentTarget); if (v !== s.a) { this.setState({ a: v }); native.tick(); } },
      ...lit('all', c === 7), ...lit('end', end), all: () => this.setState({ d: [1, 1, 1, 1, 1, 1, 1] }), end: () => this.setState({ d: [0, 0, 0, 0, 0, 1, 1] }),
      days: WD.map((name, i) => ({ name, n: name[0], on: !!s.d[i], bg: s.d[i] ? '#0a5cff' : '#eaf1fd', c: s.d[i] ? '#ffffff' : '#141b2b', flip: () => this.setState({ d: s.d.map((x, j) => j === i ? 1 - x : x) }) })),
      sum: !c ? 'No reminders' : (c === 7 ? 'Every day' : end ? 'Weekends' : c > 4 ? c + ' days a week' : on.length === 1 ? on[0] : on.slice(0, -1).join(', ') + ' and ' + on[on.length - 1]) + ' at ' + clock(s) };
  }
};
const clock = (r) => r.h + ':' + String(r.m).padStart(2, '0') + (r.a ? ' PM' : ' AM');
const begin = () => { S.start = midnight(Date.now()); S.skip = 0; save(); if (weekday(S.start)) go('FirstWeek'); else { S.on = true; save(); home(); } };
PAGES.FirstWeek = class extends Screen {
  N = Math.max(1, startN()); sum = () => this.state.v.reduce((a, b) => a + b, 0); max = S.goal === 'quit' ? 0 : S.limit;
  note() { const left = this.max - this.sum(); return left < 0 ? (this.max ? 'That’s over your limit, so we’ll start counting from today.' : 'We’ll start counting from today.') : !this.max ? 'Off to a good start.' : left ? 'You have ' + plural(left, 'drink') + ' left this week.' : 'You’re right at your limit for this week.'; }
  state = { i: 0, v: Array(Math.max(1, startN())).fill(0), done: false };
  vals() {
    const s = this.state, N = this.N, put = (x) => this.setState({ v: s.v.map((y, j) => j === s.i ? x : y) });
    return { ask: !s.done, done: s.done, note: this.note(), day: WD[s.i], n: s.v[s.i], slide: s.i % 2 ? 'inA' : 'inB', label: s.i === N - 1 ? 'Finish' : 'Next day', canBack: s.i > 0,
      down: () => put(Math.max(0, s.v[s.i] - 1)), up: () => put(Math.min(30, s.v[s.i] + 1)), next: () => this.setState(s.i < N - 1 ? { i: s.i + 1 } : { done: true }), prev: () => this.setState({ i: s.i - 1 }),
      week: weekDots([0, 1, 2, 3, 4, 5, 6].map((j) => j < s.i || s.done && j < N ? 'g' : 'o'), s.done ? N : s.i) };
  }
};
PAGES.LockScreen = class extends Screen { vals() { const r = S.remind || { h: 9, m: 0, a: 1 }; return { date: show(today(), { weekday: 'long', month: 'long', day: 'numeric' }), time: r.h + ':' + String(r.m).padStart(2, '0') }; } };

PAGES.Today = class extends OrbScreen {
  w = nowW(); n = nowN();
  state = { fill: fill(this.w), x: S.days[this.n] ?? 0, view: S.days[this.n] == null ? 'ask' : good(this.n) ? 'good' : 'over' };
  componentDidMount() { if (this.props.params.pour) this.log(this.props.params.pour.x); }
  log(x) {
    logDay(this.n, x); const f = fill(this.w), ok = good(this.n);
    this.setState({ x, fill: f, view: ok ? 'good' : 'over' }); if (f !== this.state.fill) this.pour(f);
    if (f === 7) this.tm = setTimeout(() => { if (here?.name === 'Today' && !S.gifts[this.w]) go('GoodWeek', { w: this.w }, 'fresh'); }, 2300);
  }
  vals() {
    const s = this.state, w = this.w, over = total(w) - limitOf(w), quit = !limitOf(w), gave = !!S.gifts[w];
    return { ...orbBits(this), skip: openSheet, demo: !native.on, ask: s.view === 'ask' && !quit, askq: s.view === 'ask' && quit, good: s.view === 'good', over: s.view === 'over', can: !gave && s.fill < 7, done: gave || s.fill === 7, n: s.x,
      down: () => this.setState({ x: Math.max(0, s.x - 1) }), up: () => this.setState({ x: Math.min(30, s.x + 1) }), save: () => this.log(s.x), yes: () => this.log(0), no: () => this.log(1),
      again: () => { clearTimeout(this.tm); delete S.days[this.n]; save(); const f = fill(w); this.setState({ view: 'ask', fill: f }); this.pour(f); },
      head: plural(s.fill, 'good day') + '.', sub: s.fill === 7 ? 'Your orb is full.' : quit ? 'Your orb is filling up.' : over === 0 ? 'You’re right at your limit.' : 'You’re under your limit.',
      hint: s.view === 'over' ? (quit ? 'A fresh orb starts Monday' : over + ' over your limit. A fresh orb starts Monday.') : s.fill === 7 ? 'A fresh orb starts Monday' : ofLimit(w), week: weekDots(marks(w), this.n % 7) };
  }
};
PAGES.CatchUp = class extends OrbScreen {
  L = this.props.params.list; w = Math.floor(this.L[0] / 7); before = fill(this.w);
  state = { i: 0, v: this.L.map(() => 0), fill: fill(this.w), done: false };
  to(i, end) { const v = this.state.v; this.L.forEach((n, j) => { if (j < i || end) logDay(n, v[j]); else delete S.days[n]; }); save(); const f = fill(this.w); this.setState({ i, done: end, fill: f }); if (f !== this.state.fill) this.pour(f); }
  vals() {
    const s = this.state, L = this.L, n = L[s.i], put = (x) => this.setState({ v: s.v.map((y, j) => j === s.i ? x : y) }), f = s.fill, m = marks(this.w), sum = total(this.w) + (s.done ? 0 : s.v[s.i]);
    const day = n === nowN() ? 'today' : n === nowN() - 1 ? 'yesterday' : 'on ' + WD[n % 7];
    return { ...orbBits(this), ask: !s.done, done: s.done, day, n: s.v[s.i], slide: s.i % 2 ? 'inA' : 'inB', count: s.done ? '' : 'Day ' + (s.i + 1) + ' of ' + L.length, canBack: s.i > 0, label: s.i === L.length - 1 ? 'Finish' : 'Next day',
      down: () => put(Math.max(0, s.v[s.i] - 1)), up: () => put(Math.min(30, s.v[s.i] + 1)), next: () => s.i < L.length - 1 ? this.to(s.i + 1, false) : this.to(s.i, true), prev: () => this.to(s.i - 1, false),
      restart: () => { this.setState({ v: L.map(() => 0) }); this.to(0, false); }, finish: () => home(),
      result: total(this.w) > limitOf(this.w) ? 'Thanks for being honest.' : f === 7 ? 'Your orb is full.' : plural(f, 'good day') + '. ' + (7 - f) + ' to go.', hint: limitOf(this.w) ? sum + ' of ' + plural(limitOf(this.w), 'drink') + ' that week'.replace('that', this.w === nowW() ? 'this' : 'that') : 'Any drink ends the week', week: weekDots(m, n % 7) };
  }
};
PAGES.GoodWeek = class extends Rolling {
  DEEP = true; w = this.props.params.w; was = S.gifts[this.w]; gift = this.was || LITERS[S.plan]; from = given() - (this.was || 0);
  state = { view: this.was ? 'done' : 'full', fill: 7, num: !!this.was };
  go = () => {
    if (this.busy || S.gifts[this.w]) return;
    if (!canGive(this.w)) return go('Paywall', { w: this.w });
    S.gifts[this.w] = this.gift; save();
    const o = this.o;
    if (!o || calm()) { this.setState({ view: 'done', num: true }); return; }
    this.busy = true; o.light(); this.setState({ view: 'go', num: false });
    const t0 = performance.now(), ease = (x) => { x = Math.max(0, Math.min(1, x)); return x * x * x * (x * (6 * x - 15) + 10); };
    let lit = false, shown = false, told = false; o.wake();
    o.tick = (now) => {
      const t = (now - t0) / 1000, c = Math.max(0, Math.min(1, (t - 0.72) / 1.08)), pull = 0.16 * c + 0.84 * c * c * c * c;
      o.dr = t < 1.8 ? ease(t / 0.5) * (1 - pull) : 0; o.dy = 0.55 * ease(t / 0.7) + 0.25 * Math.min(t, 1.8) + 1.1 * c * c * c;
      o.k = 1 - 0.04 * ease(t / 0.5) * (1 - c * c * c) + (t > 1.72 ? 0.04 * Math.sin(Math.min(1, (t - 1.72) / 0.6) * Math.PI) : 0);
      if (t > 1.68 && !lit) { lit = true; o.hit(1.5); }
      if (t > 1.7 && !shown) { shown = true; this.setState({ num: true }); }
      if (t > 1.85 && !told) { told = true; this.setState({ view: 'done' }); if (native.on) setTimeout(() => toast('Test version. No water is sent yet.'), 700); }
      if (t > 2.5) { o.tick = null; o.dr = o.dy = 0; o.k = 1; this.busy = false; }
    };
  };
  vals() {
    const s = this.state, to = this.from + this.gift, on = (k, v) => ({ [k + 'Op']: v ? 1 : 0, [k + 'Vis']: v ? 'visible' : 'hidden', [k + 'Y']: v ? 'none' : 'translateY(10px)' });
    return { ...orbBits(this), still: 'img/orb-deep.webp', orbAlt: 'Your full orb', go: this.go, ...on('full', s.view === 'full'), ...on('done', s.view === 'done'), glow: s.num ? 1 : 0,
      give: canGive(this.w) ? 'Donate now' : 'Donate with a plan', ask: !canGive(this.w), later: () => { S.passed[this.w] = 1; save(); home(); },
      sub: limitOf(this.w) ? 'You stayed under your limit.' : 'A whole week, alcohol-free.', liters: commas(this.gift), total: commas(to), size: to > 999 ? '64px' : '82px', gap: to > 999 ? '-7px' : '-17px', sent: nextFirst(),
      next: () => this.w >= 3 && S.plan === 'free' && !S.asked ? go('Paywall', {}, 'fresh') : home(),
      numOp: s.num ? 1 : 0, numBlur: s.num ? 'blur(0px) drop-shadow(0 2px 10px rgba(0,36,150,.42))' : 'blur(18px) drop-shadow(0 2px 10px rgba(0,36,150,0))', numSc: s.num ? 'scale(1)' : 'scale(1.14)',
      numTr: s.num ? 'opacity .55s ease, filter .75s cubic-bezier(.2,.7,.2,1), transform .85s cubic-bezier(.2,.8,.2,1)' : 'opacity .2s, filter .2s, transform 0s .2s', cols: this.cols(this.from, to, s.num, 0.75) };
  }
};
PAGES.Craving = class extends Screen {
  end = Date.now() + 6e5; state = { t: 600 };
  componentDidMount() { this.timer = setInterval(() => this.setState({ t: Math.max(0, Math.round((this.end - Date.now()) / 1000)) }), 500); }
  componentWillUnmount() { clearInterval(this.timer); }
  vals() { const t = this.state.t; return { clock: t ? Math.floor(t / 60) + ':' + String(t % 60).padStart(2, '0') : 'Done', has: !!S.why.trim(), why: S.why.trim().slice(0, 90) }; }
};
// Every card in view holds a live orb. Cards out of view go back to a still, so only two or three ever run at once.
PAGES.Progress = class extends OrbScreen {
  orbs = new Map(); refs = {}; at = null;
  watch = new IntersectionObserver((list) => { for (const e of list) { const h = e.target, o = this.orbs.get(h); if (e.isIntersecting && !o) this.orbs.set(h, this.orb(h, fill(h.week) / 7)); else if (!e.isIntersecting && o) this.rest(h); } }, { rootMargin: '0px 30px' });
  rest(h) { this.orbs.get(h).stop(); this.orbs.delete(h); const img = h.querySelector('img'), c = h.querySelector('canvas'), fresh = c.cloneNode(); img.style.opacity = 1; fresh.style.opacity = 0; c.replaceWith(fresh); h.style.transform = ''; }
  ref = (k) => this.refs[k] ??= (el) => { if (el) { el.week = k; this.watch.observe(el); } };
  slide = (e) => { const x = e.currentTarget.scrollLeft, d = this.at == null ? 0 : x - this.at; this.at = x; for (const o of this.orbs.values()) { o.vx = Math.max(-260, Math.min(260, o.vx + d * 7)); o.wake(); } };
  componentWillUnmount() { this.watch.disconnect(); for (const o of this.orbs.values()) o.stop(); }
  vals() {
    const w = nowW(), cards = [];
    for (let k = w; k >= Math.max(0, w - 11); k--) { const f = fill(k), m = marks(k); cards.push({ orb: this.ref(k), name: k === w ? (w ? 'This week' : 'Your first week') : 'Week ' + (k + 1), dates: dates(k), src: ORBS[f], cap: f === 7 ? 'Full orb' : f ? plural(f, 'good day') : k === w ? 'Starts today' : 'No good days', open: () => go('Week', { w: k }), dots: m.map((x) => ({ t: x === 'g', bg: x === 'g' ? '#0a5cff' : x === 'd' ? '#cfdcf2' : 'transparent', bd: x === 'o' ? '1.5px solid #b9c5dc' : '0' })) }); }
    return { cards, slide: this.slide, many: w > 0, saved: '$' + commas(saved()), days: commas(goodDays()), liters: commas(given()) };
  }
};
PAGES.AllWeeks = class extends Screen {
  vals() {
    const w = nowW(), months = []; let full = 0;
    for (let k = w; k >= 0; k--) { const f = fill(k), name = show(base() + k * 7 * DAY, { month: 'long', year: 'numeric' }); if (f === 7) full++; if (months.at(-1)?.name !== name) months.push({ name, weeks: [] }); months.at(-1).weeks.push({ n: k + 1, src: ORBS[f], label: 'Week ' + (k + 1) + ', ' + f + ' of 7 good days', open: () => go('Week', { w: k }) }); }
    return { months, title: plural(w + 1, 'week'), good: plural(full, 'full orb') };
  }
};
PAGES.Week = class extends OrbScreen {
  w = this.props.params.w; state = { fill: fill(this.w), sel: -1 };
  put(n, x) { logDay(n, Math.max(0, Math.min(30, x))); const f = fill(this.w); this.setState({ fill: f }); if (f !== this.state.fill) this.pour(f); }
  vals() {
    const w = this.w, m = marks(w), lim = limitOf(w), t = total(w);
    return { ...orbBits(this), no: w + 1, sum: dates(w) + '. ' + (lim ? plural(t, 'drink') + ', limit ' + lim + '.' : t ? plural(t, 'drink') + '.' : 'Alcohol-free.'),
      days: sevenOf(w).map((n, i) => { const x = S.days[n], early = !counts(n) && !joined(n), later = n > nowN(), on = this.state.sel === i; return { n: WD[i], c: x ?? 0, on, bg: m[i] === 'g' ? '#0a5cff' : m[i] === 'd' ? '#cfdcf2' : 'transparent', bd: m[i] === 'o' ? '1.5px solid #b9c5dc' : '0', t: on ? '' : early ? 'Before you joined' : x == null ? (later ? '' : 'Not logged') : x ? plural(x, 'drink') : 'No drinks', pick: () => { if (!early && !later) this.setState({ sel: on ? -1 : i }); }, down: () => this.put(n, (x ?? 0) - 1), up: () => this.put(n, (x ?? 0) + 1) }; }) };
  }
};
PAGES.Water = class extends Rolling {
  state = { open: false, fill: 0 }; sum = 41525 + given();
  componentDidMount() { this.tm = setTimeout(() => this.setState({ open: true }), 380); }
  again = () => { clearTimeout(this.tm); this.setState({ open: false }); this.tm = setTimeout(() => this.setState({ open: true }), 60); };
  vals() { return { again: this.again, all: commas(this.sum), mine: commas(given()) + ' liters', sent: nextFirst(), cols: this.cols(0, this.sum, this.state.open, calm() ? 0 : 1) }; }
};
const youVals = () => ({ status: 'Week ' + (nowW() + 1) + ' on ' + PLAN[S.plan], goal: S.goal === 'quit' ? 'No alcohol' : S.limit + ' a week', remind: S.remind && S.remind.d.some(Boolean) ? clock(S.remind) : 'Off', given: commas(given()) + ' liters given', plan: PLAN[S.plan], spend: '$' + S.spend });
PAGES.You = class extends Screen { vals() { return youVals(); } };
PAGES.MyOrb = class extends OrbScreen {
  l = given(); DEEP = this.l > 0; state = { fill: this.l ? 7 : fill(nowW()), tip: 1 };
  touched = () => { if (this.state.tip) this.setState({ tip: 0 }); };
  vals() { const l = this.l, orbs = Object.keys(S.gifts).length; return { ...orbBits(this), ...(l ? { still: 'img/orb-deep.webp' } : {}), show: l ? 'flex' : 'none', given: commas(l), size: l > 9999 ? '64px' : l > 999 ? '76px' : '96px', tip: this.state.tip, hint: l ? 'Give it a push' : 'Fill it once to give your first water', orbs, water: plural(Math.floor(l / 2), 'day'), sent: l ? nextFirst() : 'Not yet' }; }
};
PAGES.Plans = class extends Screen {
  vals() { const v = {}; for (const k of ['free', 'plus', 'impact']) { const on = S.plan === k; Object.assign(v, { [k + 'On']: on, [k + 'Off']: !on, [k + 'Ring']: on ? 'inset 0 0 0 2.5px #0a5cff' : 'inset 0 0 0 1.5px #c3cde0', [k]: () => { if (k === 'free') { S.plan = k; S.asked = true; save(); toast('You’re on Free.'); this.forceUpdate(); } else go('Paywall', { pick: k, plans: true }); } }); } return v; }
};
PAGES.Paywall = class extends Screen {
  state = { pick: this.props.params.pick || (S.plan === 'impact' ? 'impact' : 'plus') };
  buy = () => { S.plan = this.state.pick; S.asked = true; save(); toast(native.on ? 'Test version. You weren’t charged.' : 'You’re on ' + PLAN[S.plan] + '.'); if (this.props.params.w != null) go('GoodWeek', { w: this.props.params.w }, 'fresh'); else if (this.props.params.plans) go('You', {}, 'fresh'); else home(); };
  vals() {
    const s = this.state.pick, l = given(), one = (k) => ({ [k]: () => this.setState({ pick: k }), [k + 'On']: s === k, [k + 'Ring']: s === k ? 'inset 0 0 0 2.5px #0a5cff' : 'inset 0 0 0 1.5px #c3cde0', [k + 'Bg']: s === k ? '#f4f8ff' : '#ffffff' });
    return { ...one('plus'), ...one('impact'), buy: this.buy, label: 'Continue with ' + PLAN[s], terms: (s === 'plus' ? '$3' : '$7') + ' a month. Cancel anytime.', gave: l ? (nowW() >= 3 && S.plan === 'free' ? 'Your free weeks gave ' : 'You’ve given ') + commas(l) + ' liters.' : 'Give water for every good week.' };
  }
};
PAGES.DeleteAccount = class extends Screen {
  state = { gone: false, held: false }; p = 0; dir = 0; raf = 0; last = 0; fillRef = (el) => { this.bar = el; };
  componentWillUnmount() { cancelAnimationFrame(this.raf); }
  run = (now) => {
    const dt = Math.min(0.05, (now - this.last) / 1000 || 0.016); this.last = now;
    this.p = Math.max(0, Math.min(1, this.p + (this.dir > 0 ? dt / 1.8 : -dt / 0.7))); if (this.bar) this.bar.style.width = (this.p * 100).toFixed(1) + '%';
    if (this.p >= 1) { this.raf = 0; S = fresh(); save(); this.setState({ gone: true }); return; }
    this.raf = this.dir > 0 || this.p > 0 ? requestAnimationFrame(this.run) : 0;
  };
  hold(d) { this.dir = d; this.setState({ held: d > 0 }); if (!this.raf) { this.last = performance.now(); this.raf = requestAnimationFrame(this.run); } }
  you = youVals();
  vals() { const s = this.state; return { ...this.you, ask: !s.gone, gone: s.gone, word: s.held ? 'Keep holding' : 'Hold to delete', fillRef: this.fillRef, press: () => this.hold(1), lift: () => { if (this.dir > 0) this.hold(-1); }, key: (e) => { if ((e.key === ' ' || e.key === 'Enter') && !e.repeat) { e.preventDefault(); this.hold(1); } }, stop: (e) => e.preventDefault() }; }
};

// ---- taps on links: most just open the next screen, these also remember something ----
$('stage').addEventListener('click', (e) => {
  const a = e.target.closest('a[href$=".dc.html"]');
  if (!a) { const b = e.target.closest('button'); if (here.name === 'Help' && b) { const n = b.textContent.match(/1-[\d-]+|\d{3}/)?.[0].replace(/-/g, ''); if (native.on && n) native.call(n); else toast('In the real app, this starts the call.'); } if (b && /drinks$|^Less$|^More$/.test(b.getAttribute('aria-label') || '')) native.tap(); return; }
  e.preventDefault(); if (a.closest('.out')) return;
  const to = a.getAttribute('href').replace('.dc.html', ''), me = live.screen, edit = here.params.edit, words = a.textContent.trim(), skipped = words === 'Skip';
  if (a.getAttribute('aria-label') === 'Back') return here.name === 'Help' || past.length ? back() : go(to, {}, 'back');
  const from = here.name;
  if (from === 'Main' && to === 'SignIn' && S.on && !S.out) return home();
  if (from === 'SignIn' && to === 'Goal') return me.enter();
  if (from === 'Goal' && to === 'Spend') { S.goal = 'quit'; save(); return edit ? done(S.limits[nowW()] != null ? 'Saved. It starts Monday.' : 'Saved.') : go('Spend'); }
  if (from === 'Goal' && to === 'CutBack') return go('CutBack', { edit });
  if (from === 'CutBack' && to === 'Spend') { S.goal = 'cut'; S.limit = me.state.n; return edit ? done(S.limits[nowW()] != null ? 'Saved. It starts Monday.' : 'Saved.') : (save(), go('Spend')); }
  if (from === 'Spend' && to === 'Why') { if (!skipped) S.spend = me.state.n; return edit ? done('Saved.') : (save(), go('Why')); }
  if (from === 'Why' && to === 'Reminder') { if (!skipped) S.why = me.text; return edit ? done('Saved.') : (save(), go('Reminder')); }
  if (from === 'Reminder' && to === 'FirstWeek') { S.remind = skipped ? null : { ...me.state }; const next = (ok) => { book(); edit ? done(ok ? 'Saved.' : 'Turn on notifications in Settings to get these.') : (save(), begin()); }; return skipped || !native.on ? next(true) : native.allow().then(next); }
  if (from === 'FirstWeek' && to === 'Today') { me.state.v.forEach((x, i) => { S.days[i] = x; }); S.pre = me.sum() <= me.max; S.on = true; save(); return home(); }
  if (from === 'LockScreen') { if (words === 'No drinks today' && canLogNow()) return go('Today', { pour: { x: 0 } }, 'fresh'); return home(); }
  if (from === 'You' && ['Goal', 'Reminder', 'Why', 'Spend'].includes(to)) return go(to, { edit: true });
  if (from === 'You' && to === 'Main') { S.out = true; save(); return go('Main', {}, 'fresh'); }
  if (from === 'DeleteAccount' && to === 'You') return back();
  if (from === 'DeleteAccount' && to === 'Main') return go('Main', {}, 'fresh');
  if (from === 'Privacy') return toast('The full policy comes with the real app.');
  if (from === 'Paywall' && to === 'Paywall') return toast('Nothing to restore yet.');
  if (from === 'Paywall' && to === 'Today') { S.asked = true; if (here.params.w != null) S.passed[here.params.w] = 1; save(); return here.params.plans ? back() : home(); }
  if (to === 'Today') return home();
  go(to);
});
$('tabs').addEventListener('click', (e) => { const t = e.target.closest('button')?.dataset.tab; if (!t || (here.name === t)) return; if (t === 'Today') home(); else go(t, {}, 'fresh'); });

// ---- fitting the phone to the window, and the water behind it ----
let framed = false, H = 844, scale = 1;
const safeTop = () => parseFloat(getComputedStyle($('safe')).paddingTop) || 0; // room the phone keeps for its own clock
function fit() {
  if (document.activeElement?.tagName === 'TEXTAREA' && innerWidth < 600) return;
  framed = innerWidth >= 600; document.documentElement.className = framed ? 'framed' : 'full';
  const p = $('phone').style;
  if (framed) { const k = Math.min(1.1, (innerHeight - 28) / 868, (innerWidth - 28) / 414); H = 844; p.width = '414px'; p.height = '868px'; p.transform = 'translate(' + (innerWidth - 414 * k) / 2 + 'px,' + (innerHeight - 868 * k) / 2 + 'px) scale(' + k + ')'; }
  else { const s = Math.max(0, 48 - safeTop()), k = Math.min(innerWidth / 390, innerHeight / (844 - s)); H = innerHeight / k + s; p.width = '390px'; p.height = H + 'px'; p.transform = 'translate(' + (innerWidth - 390 * k) / 2 + 'px,' + -s * k + 'px) scale(' + k + ')'; scale = k; }
  const side = framed ? 0 : -Math.ceil(Math.max(0, (innerWidth / scale - 390) / 2)) - 1, sea = $('sea').style;
  sea.left = sea.right = side + 'px'; sea.height = H + 130 + 'px';
  if (here) { tide(); tabs(TABS[here.name]); }
}
const tide = () => { const y = SEA_AT[here.name]; $('sea').classList.toggle('full', y < 0); $('sea').style.transform = 'translateY(' + (y > 0 ? H - 844 + y : y ? -110 : H + 60) + 'px)'; };
const tick = () => { $('clock').textContent = new Date().toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit' }).replace(/ .*/, ''); };
tick(); setInterval(tick, 5000);
addEventListener('resize', fit); fit();
if (S.on && !S.out) home(); else go('Main', {}, 'fresh');
book();
// Left open overnight: move on to the new day when it comes back into view
let seen = today();
document.addEventListener('visibilitychange', () => { if (document.hidden || !S.on || S.out) return; book(); if (today() !== seen) { seen = today(); shut(); if (here.name !== 'Craving') home(); } });
// A tap on a reminder. "No drinks today" logs it and the drop melts in
native.onReminder((what) => { if (!S.on || S.out) return; seen = today(); if (what === 'none' && canLogNow()) go('Today', { pour: { x: 0 } }, 'fresh'); else home(); });
// Test build only: hold the word Instead to skip ahead
if (native.test) { let t = 0; const off = () => clearTimeout(t); $('stage').addEventListener('pointerdown', (e) => { off(); if (here.name === 'Today' && e.target.textContent === 'Instead') t = setTimeout(() => { native.land(); openSheet(); }, 700); }); for (const n of ['pointerup', 'pointercancel']) $('stage').addEventListener(n, off); }
try { water($('sea'), { y: 34, amp: 0.75, head: 80, deep: 420, tail: 0 }); } catch (_) {}
document.fonts?.ready.then(() => tabs(TABS[here.name]));
