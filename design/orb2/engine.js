orbRef = (el) => { if (el && !this.o) this.o = this.orb(el, this.state.fill / 7); };
componentWillUnmount() { if (this.o) this.o.stop(); clearTimeout(this.tm); }
pour(n) { const o = this.o; if (!o) return; if (this.ORBS) o.img.src = this.ORBS[n]; const up = n / 7 > o.goal; o.goal = n / 7; if (up && this.KIND === 'lens') { if (o.fall < 0) { o.fall = 0; o.dy = 0.80; o.dv = 0; } } else { o.fall = -1; o.dr = 0; o.tf = o.goal; o.land = up ? (o.f + o.goal) / 2 : 9; } o.wake(); }
orb(host, level) {
const still = matchMedia('(prefers-reduced-motion: reduce)'), img = host.querySelector('img'), cv = host.querySelector('canvas');
const o = { img, tick: null, tx: 0, ty: 0, k: 1, f: level, vf: 0, tf: level, s: 0, vs: 0, w: 0, x: 0, y: 0, vx: 0, vy: 0, ax: 0, ay: 0, bx: 0, by: 0, px: 0, py: 0, pa: 0, vp: 0, goal: level, fall: -1, dy: 0, dv: 0, dr: 0, j: 9, z: 0, land: 9, full: level > 0.99 };
let gl = null, U = {}, raf = 0, last = 0, T = 9, seen = true, awake = performance.now() + 40000, down = false, gx = 0, gy = 0, lx = 0, ly = 0, dead = false, res = this.RES, slow = 0;
const size = () => { const k = Math.min(devicePixelRatio || 1, res) * host.offsetWidth * 1.4; cv.width = cv.height = Math.round(Math.min(760, Math.max(120, k))); };
const light = () => {
if (gl || dead) return;
gl = cv.getContext('webgl', { alpha: true, premultipliedAlpha: true, antialias: false });
if (!gl) { dead = true; return; }
const pr = gl.createProgram();
for (const [k, src] of [[gl.VERTEX_SHADER, 'attribute vec2 a;void main(){gl_Position=vec4(a,0,1);}'], [gl.FRAGMENT_SHADER, this.SHADE]]) { const s = gl.createShader(k); gl.shaderSource(s, src); gl.compileShader(s); gl.attachShader(pr, s); }
gl.bindAttribLocation(pr, 0, 'a'); gl.linkProgram(pr);
if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) { dead = true; gl = null; return; }
gl.useProgram(pr); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
for (const n of ['R', 'V', 'T', 'F', 'S', 'W', 'G', 'K', 'P', 'D', 'J']) U[n] = gl.getUniformLocation(pr, n);
cv.addEventListener('webglcontextlost', (e) => { e.preventDefault(); dead = true; gl = null; cv.style.opacity = 0; img.style.opacity = 1; });
cv.style.transition = 'none'; img.style.transition = 'opacity .1s'; size(); paint(); cv.style.opacity = 1; img.style.opacity = 0;
};
const paint = () => {
if (!gl) return;
gl.viewport(0, 0, cv.width, cv.height); gl.uniform2f(U.R, cv.width, cv.height); gl.uniform1f(U.K, 1.4); gl.uniform1f(U.G, this.DEEP ? -1 : 0);
gl.uniform1f(U.T, T); gl.uniform1f(U.F, Math.max(0, Math.min(1, o.f))); gl.uniform1f(U.S, o.s); gl.uniform1f(U.W, o.w); gl.uniform2f(U.V, o.ax, o.ay); gl.uniform3f(U.D, o.dy, o.dr, o.z); gl.uniform1f(U.J, o.j); gl.uniform3f(U.P, o.px, o.py, o.pa);
gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.drawArrays(gl.TRIANGLES, 0, 3);
};
const lens = this.KIND === 'lens', hit = (z) => { o.j = 0; o.z = z; o.vs += lens ? 0.12 * z : 0; };
const frame = (now) => {
raf = 0; const real = (now - last) / 1000 || 0.016, dt = Math.min(0.033, real); last = now;
if (still.matches) { o.f = o.tf = o.goal; o.fall = -1; o.w = o.s = o.pa = o.ax = o.ay = o.dr = o.z = 0; host.style.transform = 'none'; paint(); return; }
if (gl && real < 0.2) { slow += real > 0.03 ? 1 : -0.5; if (slow < 0) slow = 0; if (slow > 24 && res > 0.9) { res *= 0.8; slow = 0; size(); } }
T += dt * (1 + o.w * 0.3); if (o.tick) o.tick(now);
for (let i = 0; i < 2; i++) { const h = dt / 2;
const [fk, fc] = lens ? [26, 9.6] : [15, 7.4];
o.vf += (fk * (o.tf - o.f) - fc * o.vf) * h; o.f += o.vf * h;
o.vs += (-34 * o.s - 2.6 * o.vs) * h; o.s += o.vs * h;
o.vx += ((down ? 240 : 150) * ((down ? gx : 0) - o.x) - (down ? 27 : 19) * o.vx) * h; o.vy += ((down ? 240 : 150) * ((down ? gy : 0) - o.y) - (down ? 27 : 19) * o.vy) * h; o.x += o.vx * h; o.y += o.vy * h;
const lim = lens ? 0.045 : 0.085, wx = lim * Math.tanh(o.vx / 420), wy = -lim * Math.tanh(o.vy / 420);
o.bx += (180 * (wx - o.ax) - 23 * o.bx) * h; o.by += (180 * (wy - o.ay) - 23 * o.by) * h; o.ax += o.bx * h; o.ay += o.by * h;
o.vp += (190 * ((down ? 1 : 0) - o.pa) - 25 * o.vp) * h; o.pa += o.vp * h;
o.j += h;
if (o.fall >= 0) { o.fall += h; const g = Math.min(1, o.fall / 0.26); o.dr = 0.105 * g * g * (3 - 2 * g); if (o.fall > 0.2) { o.dv += 9.5 * h; o.dy -= o.dv * h; } if (o.dy < o.f * 2.16 - 1.08) { o.fall = -1; o.tf = o.goal; hit(1); } }
else if (lens && o.dr > 0) { o.dy -= o.dv * h * 0.4; o.dr = Math.max(0, o.dr - h * 0.5); }
if (!lens && o.f > o.land) { o.land = 9; hit(1); }
if (o.goal > 0.99 && !o.full && o.f > 0.975) { o.full = true; hit(1.7); }
if (o.goal < 0.99) o.full = false;
o.vs -= o.vx * h * 0.0022 * (down ? 1 : 0.6); }
o.w += (Math.min(1, Math.hypot(o.vx, o.vy) / 700) - o.w) * (1 - Math.exp(-dt * (down ? 6 : 1.1))); o.s = Math.max(-0.22, Math.min(0.22, o.s));
host.style.transform = 'translate(' + (o.x + o.tx).toFixed(2) + 'px,' + (o.y + o.ty + Math.sin(T * 0.8) * 3).toFixed(2) + 'px) scale(' + o.k.toFixed(4) + ')';
paint(); if (seen && (now < awake || o.tick)) raf = requestAnimationFrame(frame);
};
const go = () => { if (!raf && seen) { last = performance.now(); raf = requestAnimationFrame(frame); } };
o.wake = () => { awake = performance.now() + 60000; go(); };
const scale = () => host.offsetWidth / host.getBoundingClientRect().width;
const press = (e) => { const r = host.getBoundingClientRect(); o.px = Math.max(-1, Math.min(1, (e.clientX - r.left) / r.width * 2 - 1)); o.py = Math.max(-1, Math.min(1, 1 - (e.clientY - r.top) / r.height * 2)); lx = e.clientX; ly = e.clientY; gx = o.x; gy = o.y; down = true; if (o.j > 0.9) { o.j = 0; o.z = 0.4; } try { host.setPointerCapture(e.pointerId); } catch (_) {} o.wake(); if (this.touched) this.touched(); };
const move = (e) => { if (down) { const k = scale(); gx = (e.clientX - lx) * k; gy = (e.clientY - ly) * k; const m = Math.hypot(gx, gy), t = m ? 34 * (1 - Math.exp(-m / 60)) / m : 0; gx *= t; gy *= t; } o.wake(); };
const lift = () => { if (down) { down = false; } o.wake(); };
const first = () => { light(); o.wake(); };
host.addEventListener('pointerdown', press); host.addEventListener('pointermove', move); host.addEventListener('pointerup', lift); host.addEventListener('pointercancel', lift);
addEventListener('pointerdown', first); addEventListener('pointermove', first);
const io = new IntersectionObserver((en) => { seen = en[en.length - 1].isIntersecting; if (seen) go(); }); io.observe(host.parentNode);
o.stop = () => { cancelAnimationFrame(raf); raf = 0; seen = false; io.disconnect(); removeEventListener('pointerdown', first); removeEventListener('pointermove', first); const x = gl && gl.getExtension('WEBGL_lose_context'); if (x) x.loseContext(); };
o.light = light; o.hit = hit; if (this.live) light(); go(); return o;
}
