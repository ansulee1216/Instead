// The orb: seven drops drawn as real liquid, with weight and drag.
const ORBS = Array.from({ length: 8 }, (_, i) => 'img/orb' + i + '.webp');
const SHADE = `precision highp float;uniform vec2 R,V;uniform float T,F,S,W,G,K;uniform vec3 P,D;uniform float J;
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
vec2 squish(vec2 p){float m=length(V);if(m<.0005)return p;vec2 d=V/m;float a=dot(p,d);m=min(m,.45);return p+d*a*(1./(1.+m)-1.)+(p-d*a)*(m*.42);}
vec3 env(vec3 d){
 vec3 c=mix(vec3(.50,.71,1.),vec3(.98,.99,1.),smoothstep(-.8,.5,d.y));
 c=mix(c,vec3(.13,.33,.90),exp(-pow((d.y+.12)*4.2,2.))*.42);
 return c;}
float flow(vec2 q){q*=1.35;q+=.62*sin(q.yx*1.25+vec2(T*.42,-T*.33));q+=.34*sin(q.yx*2.3+vec2(-T*.47,T*.38)+1.7);return .5+.5*sin(q.x*1.75+q.y*1.35+T*.35);}
vec3 silk(vec2 q,float dp){float f=flow(q),g=flow(q*.8+vec2(3.1,-1.7));
 vec3 c=mix(vec3(.16,.60,1.),vec3(.02,.37,1.),smoothstep(0.,.5,dp));c=mix(c,vec3(.05,.20,.90),smoothstep(.40,1.05,dp));
 c=mix(c,vec3(.07,.18,.95),smoothstep(.55,1.,g)*.62);c=mix(c,vec3(.10,.66,1.),smoothstep(.45,.95,f)*.70);
 float h=flow(q.yx*.9-vec2(2.4,.6));c=mix(c,vec3(.20,.50,1.),smoothstep(.55,1.,h)*.40);
 c=mix(c,vec3(.60,.92,1.),pow(smoothstep(.62,1.,f),2.)*.58);return c;}
float arc(float an,float rho,float a0,float r0,float w,float sp){float d=abs(mod(an-a0+3.14159,6.28318)-3.14159);float k=smoothstep(sp,0.,d);k=k*k*(3.-2.*k);return exp(-pow((rho-r0)/(w*(.35+.65*k)+.002),2.))*smoothstep(0.,.35,k);}
float shine(vec3 n){float an=atan(n.y,n.x),rho=length(n.xy);
 return .95*arc(an,rho,2.12,.835,.070,1.05)+.55*arc(an,rho,-.92,.900,.045,.95)+.30*exp(-dot(n.xy-vec2(-.30,.46),n.xy-vec2(-.30,.46))*5.5);}
vec4 gloss(vec3 c,float a,vec3 n,vec3 ref,float fr,float tint){float nv=clamp(n.z,0.,1.);
 c=mix(c,vec3(.04,.22,.84),pow(1.-nv,2.6)*.42*tint);
 float hl=shine(n)*1.6;c=c*(1.-fr*.55)+min(ref,1.)*fr*.55;c=mix(c,vec3(1.),clamp(hl*.62,0.,.94));
 c=mix(c,vec3(1.),max(G,0.)*(.35+.4*nv));a=clamp(a+clamp(hl*.62,0.,1.),0.,1.);return vec4(min(c,1.)*a,a)*smoothstep(0.,.20,nv);}

float ring(float d){float e=d-J*1.25;return D.z*exp(-pow(e/(e<0.?.34+J*.7:.16+J*.20),2.))*exp(-J*2.1)*smoothstep(0.,.08,J);}
// seven drops: good days melt into the middle, the rest drift around it as clear beads
vec4 smn(vec4 a,vec4 b,float k){float h=clamp(.5+.5*(b.x-a.x)/k,0.,1.);return vec4(mix(b.x,a.x,h)-k*h*(1.-h),mix(b.y,a.y,h),0.,0.);}
vec4 map(vec3 p){p.xy=squish(p.xy);float n=F*7.,sp=D.y,g=1.-sp;if(sp>.001){n=0.;for(int i=0;i<7;i++)n+=clamp(g*1.72-float(i)*.12,0.,1.);}
 float r=n<.02?.001:sp>.001?.92*pow(max(n-.6,.0)/6.4,.42)+.001:.32+.60*pow(clamp(F,0.,1.),.62);
 float wb=(.010+.022*W)*(sin(p.x*3.+T*1.2)*sin(p.y*2.7-T)+.6*sin(p.z*3.+T*.8));
 vec4 m=vec4(length(p)-r+wb,1.,0.,0.);
 for(int i=0;i<7;i++){float f=float(i),j=sp>.001?clamp(g*1.72-f*.12,0.,1.):clamp(n-f,0.,1.);if(j>.995)continue;float a=f*.8976+T*.32+.11*sin(T*.5+f*1.7)+D.x,e=1.-smoothstep(0.,1.,j);
  float ds=mix(.15,.985+.05*sin(T*.9+f*2.),e);vec3 c=vec3(cos(a),sin(a),.24*sin(T*.7+f*2.4))*ds;float br=.170+.02*sin(T*1.1+f)+(sp>.001?.095:0.);
  m=smn(vec4(length(p-c)-br,sp>.001?1.:j,0.,0.),m,mix(.34,.17,e));}
 if(abs(P.z)>.002){vec3 e=p-vec3(P.xy,.55);m.x+=P.z*.055*exp(-dot(e,e)*5.);}return m;}
vec3 nrm(vec3 p){vec2 e=vec2(.01,-.01);return normalize(e.xyy*map(p+e.xyy).x+e.yyx*map(p+e.yyx).x+e.yxy*map(p+e.yxy).x+e.xxx*map(p+e.xxx).x);}
void main(){
 vec2 u=(gl_FragCoord.xy*2.-R)/R.y*K;vec4 o=vec4(0);
 if(length(u)<1.42){vec3 p=vec3(u,1.15);float d=1.;
 for(int i=0;i<34;i++){d=map(p).x;if(d<.003||p.z<-1.)break;p.z-=max(d*.85,.005);}
 if(d<.02){
  float bl=clamp(map(p).y,0.,1.);bl=smoothstep(.05,.8,bl);vec3 n=nrm(p);float nv=clamp(n.z,0.,1.),fr=.035+.965*pow(1.-nv,4.2);vec3 rr=refract(vec3(0,0,-1),n,.75);
  float t=.04;for(int i=0;i<10;i++){t+=max(-map(p+rr*t).x*.9,.01);}
  vec2 m=(p+rr*t*.55).xy;vec3 c=silk(m*1.35,clamp((.85-m.y)/1.7,0.,1.));c=mix(vec3(.55,.85,1.),c,smoothstep(0.,.6,t));
  c+=vec3(.20,.50,.45)*pow(max(dot(n,normalize(vec3(.40,-.78,.42))),0.),2.6)*.85;
  c=mix(c,c*vec3(.42,.72,.97),max(-G,0.));
  c+=vec3(.34,.42,.30)*ring(length(m));
  vec3 g=mix(vec3(.88,.945,1.),vec3(.36,.62,.99),pow(1.-nv,1.5));g+=vec3(.3)*pow(max(dot(n,normalize(vec3(.40,-.78,.42))),0.),3.);
  o=gloss(mix(g,c,bl),mix(.62+.35*pow(1.-nv,1.5),1.,smoothstep(0.,.35,bl)),n,env(reflect(vec3(0,0,-1),n)),fr,bl);}
 }gl_FragColor=o;}`;
class OrbScreen extends Screen {
RES = 2; KIND = 'drops'; SHADE = SHADE; ORBS = ORBS;
orbRef = (el) => { if (el && !this.o) this.o = this.orb(el, this.state.fill / 7); };
componentWillUnmount() { if (this.o) this.o.stop(); clearTimeout(this.tm); }
pour(n) { const o = this.o; if (!o) return; if (this.ORBS) o.img.src = this.ORBS[n]; const up = n / 7 > o.goal; o.goal = n / 7; if (up && this.KIND === 'lens') { if (o.fall < 0) { o.fall = 0; o.dy = 0.80; o.dv = 0; } } else { o.fall = -1; o.dr = 0; o.tf = o.goal; o.land = up ? (o.f + o.goal) / 2 : 9; } o.wake(); }
orb(host, level) {
const still = matchMedia('(prefers-reduced-motion: reduce)'), img = host.querySelector('img'), cv = host.querySelector('canvas');
const o = { img, tick: null, tx: 0, ty: 0, k: 1, f: level, vf: 0, tf: level, s: 0, vs: 0, w: 0, x: 0, y: 0, vx: 0, vy: 0, ax: 0, ay: 0, bx: 0, by: 0, px: 0, py: 0, pa: 0, vp: 0, goal: level, fall: -1, dy: 0, dv: 0, dr: 0, j: 9, z: 0, land: 9, full: level > 0.99 };
let gl = null, U = {}, raf = 0, last = 0, T = 9.3, seen = true, awake = performance.now() + 40000, down = false, gx = 0, gy = 0, lx = 0, ly = 0, dead = false, res = this.RES, slow = 0;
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
host.style.transform = 'translate(' + (o.x + o.tx).toFixed(2) + 'px,' + (o.y + o.ty + Math.sin((T - 9.3) * 0.8) * 3).toFixed(2) + 'px) scale(' + o.k.toFixed(4) + ')';
paint(); if (seen && (now < awake || o.tick)) raf = requestAnimationFrame(frame);
};
const go = () => { if (!raf && seen) { last = performance.now(); raf = requestAnimationFrame(frame); } };
o.wake = () => { awake = performance.now() + 60000; go(); };
const scale = () => host.offsetWidth / host.getBoundingClientRect().width;
const press = (e) => { const r = host.getBoundingClientRect(); o.px = Math.max(-1, Math.min(1, (e.clientX - r.left) / r.width * 2 - 1)); o.py = Math.max(-1, Math.min(1, 1 - (e.clientY - r.top) / r.height * 2)); lx = e.clientX; ly = e.clientY; gx = o.x; gy = o.y; down = true; if (o.j > 0.9) { o.j = 0; o.z = 0.4; } try { host.setPointerCapture(e.pointerId); } catch (_) {} o.wake(); if (this.touched) this.touched(); };
const move = (e) => { if (down) { const k = scale(); gx = (e.clientX - lx) * k; gy = (e.clientY - ly) * k; const m = Math.hypot(gx, gy), t = m ? 34 * (1 - Math.exp(-m / 60)) / m : 0; gx *= t; gy *= t; } o.wake(); };
const lift = () => { if (down) { down = false; } o.wake(); };
const first = () => { if (gl) o.wake(); };
host.addEventListener('pointerdown', press); host.addEventListener('pointermove', move); host.addEventListener('pointerup', lift); host.addEventListener('pointercancel', lift);
addEventListener('pointerdown', first); addEventListener('pointermove', first);
const io = new IntersectionObserver((en) => { seen = en[en.length - 1].isIntersecting; if (seen) go(); }); io.observe(host.parentNode);
o.stop = () => { clearTimeout(o.soon); cancelAnimationFrame(raf); raf = 0; seen = false; io.disconnect(); removeEventListener('pointerdown', first); removeEventListener('pointermove', first); const x = gl && gl.getExtension('WEBGL_lose_context'); if (x) x.loseContext(); };
o.light = light; o.hit = hit; o.soon = setTimeout(() => { light(); o.wake(); }, 430); return o;
}

}
class Rolling extends OrbScreen {
cols(from, to, open, dur) {
const b = to.toLocaleString('en-US'), a = from.toLocaleString('en-US').padStart(b.length, ' ');
return b.split('').map((ch, i) => {
const x = a[i], list = [];
if (ch === ',') list.push(x === ',' ? ',' : ' ', ',');
else if (x === ' ') list.push(' ', ch);
else { let v = +x; list.push(v); while (v !== +ch) { v = (v + 1) % 10; list.push(v); } if (from === 0 && i) for (let k = 1; k <= 10; k++) list.push((+ch + k) % 10); }
return { list, y: 'translateY(' + (open ? -(list.length - 1) * 1.6 : 0).toFixed(2) + 'em)', tr: open ? 'transform ' + (dur + i * 0.09).toFixed(2) + 's cubic-bezier(.16,.84,.24,1)' : 'none' };
});
}
}
