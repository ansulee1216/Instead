// The water behind the first screens.
const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const SEA=`#version 300 es
precision highp float;out vec4 o;uniform vec2 R;uniform float T,K,Y,H,A,E;uniform vec4 F[24];
float h1(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fl(int i){i=clamp(i,0,95);return F[i>>2][i&3];}
float field(float x){float q=clamp(x/R.x,0.,1.)*95.;int i=int(floor(q+.5));float f=q-float(i);return fl(i-1)*.5*(.5-f)*(.5-f)+fl(i)*(.75-f*f)*1.+fl(i+1)*.5*(.5+f)*(.5+f);}
float surf(float x){float w=6.28318*(x/R.x+T/20.95),s=19.5*sin(w);
 s+=3.6*sin(x/143.-T*.31+1.3)+2.2*sin(x/83.+T*.46);
 return Y-A*s-field(x);}
// the same liquid as inside the orb
float flow(vec2 q){q*=1.35;q+=.62*sin(q.yx*1.25+vec2(T*.42,-T*.33));q+=.34*sin(q.yx*2.3+vec2(-T*.47,T*.38)+1.7);return .5+.5*sin(q.x*1.75+q.y*1.35+T*.35);}
vec3 silk(vec2 q,float dp){float f=flow(q),g=flow(q*.8+vec2(3.1,-1.7));
 vec3 c=mix(vec3(.16,.60,1.),vec3(.02,.37,1.),smoothstep(0.,.5,dp));c=mix(c,vec3(.05,.20,.90),smoothstep(.40,1.05,dp));
 c=mix(c,vec3(.07,.18,.95),smoothstep(.55,1.,g)*.62);c=mix(c,vec3(.10,.66,1.),smoothstep(.45,.95,f)*.70);
 float h=flow(q.yx*.9-vec2(2.4,.6));c=mix(c,vec3(.20,.50,1.),smoothstep(.55,1.,h)*.40);
 c=mix(c,vec3(.60,.92,1.),pow(smoothstep(.62,1.,f),2.)*.58);return c;}
void main(){
 vec2 p=vec2(gl_FragCoord.x,R.y*K-gl_FragCoord.y)/K;float s=surf(p.x),e=.75/K+.25,d=p.y-s,cx=p.x-R.x*.5;
 // the far edge of the surface, seen through clear water
 float bk=13.+5.*sin(p.x/118.+T*.42)+3.*sin(p.x/61.-T*.31),far=smoothstep(-bk-e,-bk+e,d),t=clamp(1.+d/bk,0.,1.);
 vec3 top=mix(vec3(.87,.955,1.),vec3(.56,.83,1.),t);
 float dd=max(d,0.);vec2 q=vec2(cx+dd*.12,-dd)/235.;
 vec3 c=silk(q,clamp(dd/430.,0.,1.));
 float deep=smoothstep(40.,250.,dd);c=mix(c,c*vec3(.40,.70,.97),deep*.92);c=mix(c,vec3(.035,.31,.94),smoothstep(50.,250.,dd)*.78);
 c+=vec3(.40,.55,.50)*exp(-dd/20.)*.55;
 // one long soft shine that follows the surface
 float w=sin(cx/170.-T*.16+.9),sh=exp(-pow((dd-17.-5.*w)/(3.2+2.4*max(w,0.)),2.))*smoothstep(-.1,.75,w);c=mix(c,vec3(1.),sh*.62);
 float lip=smoothstep(2.6,.4,dd);c=mix(c,vec3(.93,.985,1.),lip*.8);
 c+=(h1(gl_FragCoord.xy)-.5)/200.;
 float u=smoothstep(-e,e,d);vec3 col=mix(top,min(c,1.),u);float a=mix(far*.92,1.,u);o=vec4(col*a,a);}`;
function water(box,{y,amp,head,deep,tail}){
  const cv=document.createElement('canvas'),gl=cv.getContext('webgl2',{alpha:true,antialias:false,powerPreference:'low-power',failIfMajorPerformanceCaveat:true});
  if(!gl)return null;
  const pr=gl.createProgram();
  for(const[k,src]of[[gl.VERTEX_SHADER,'#version 300 es\nvoid main(){gl_Position=vec4(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.,0,1);}'],[gl.FRAGMENT_SHADER,SEA]]){const s=gl.createShader(k);gl.shaderSource(s,src);gl.compileShader(s);gl.attachShader(pr,s)}
  gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS)){console.warn('water',gl.getProgramInfoLog(pr));return null}
  gl.useProgram(pr);const u=n=>gl.getUniformLocation(pr,n),U={R:u('R'),T:u('T'),K:u('K'),Y:u('Y'),H:u('H'),A:u('A'),E:u('E'),F:u('F')};
  const N=96,pos=new Float32Array(N),vel=new Float32Array(N);
  let W=0,Ht=0,k=1,q=1,on=false,raf=0,last=0,acc=0,T=6,am=1,av=0,slow=0,seen=0,before=0,steady=false;const plain=()=>{on=false;dead=true;box.classList.remove('live');cv.remove()};let dead=false;
  cv.className='real';cv.setAttribute('aria-hidden','true');cv.style.cssText=`top:${-head}px;height:calc(100% + ${head+tail}px)`;box.append(cv);
  function size(){
    W=cv.clientWidth;Ht=cv.clientHeight;if(!W||!Ht)return;
    k=Math.min(devicePixelRatio||1,2,Math.sqrt(1.2e6/(W*Ht)))*q;const w=Math.round(W*k),h=Math.round(Ht*k);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}
    draw();
  }
  function draw(){
    if(!W||gl.isContextLost())return;
    gl.viewport(0,0,cv.width,cv.height);gl.uniform2f(U.R,W,Ht);gl.uniform1f(U.T,T);gl.uniform1f(U.K,cv.height/Ht);gl.uniform1f(U.Y,head+y);gl.uniform1f(U.H,Ht-tail);gl.uniform1f(U.A,amp*am);gl.uniform1f(U.E,deep);gl.uniform4fv(U.F,pos);
    gl.drawArrays(gl.TRIANGLES,0,3);box.classList.add('live');
  }
  function step(){ // ripples travel along the surface and die away
    for(let i=0;i<N;i++){const l=pos[i?i-1:0],r=pos[i<N-1?i+1:i];vel[i]+=(l+r-2*pos[i])*.16-pos[i]*.006;vel[i]*=.972}
    for(let i=0;i<N;i++)pos[i]=Math.max(-16,Math.min(16,pos[i]+vel[i]));
    av+=(1-am)*.012;av*=.955;am+=av;
  }
  function frame(t){
    raf=0;if(!on)return;const dt=Math.min(.05,(t-last)/1000||.016);last=t;T+=dt;acc+=dt;while(acc>1/60){step();acc-=1/60}
    if(++seen>20&&!steady){slow=slow?slow*.95+dt*.05:dt;if(seen>90){
      if(before&&slow>before*.9){if(slow>.036)return plain();q=1;steady=true;size()} // the phone itself caps the speed, so blurring won't help
      else if(slow>.027&&q>.55){before=slow;q*=.8;size()}else if(slow>.036)return plain();else before=0;
      seen=slow=0}}
    draw();raf=requestAnimationFrame(frame);
  }
  const go=()=>{if(on&&!raf&&!calm()&&!document.hidden){last=performance.now();raf=requestAnimationFrame(frame)}};
  function push(x,v){const c=x/W*(N-1),wd=Math.max(1.6,34/W*N);for(let i=0;i<N;i++){const z=(i-c)/wd;vel[i]+=v*Math.exp(-z*z)}}
  new ResizeObserver(size).observe(cv);
  new IntersectionObserver(e=>{on=!dead&&e.at(-1).isIntersecting;seen=0;go()}).observe(cv);
  document.addEventListener('visibilitychange',()=>{if(document.hidden){cancelAnimationFrame(raf);raf=0}else go()});
  cv.addEventListener('webglcontextlost',plain);
  let px=null,py=0;
  addEventListener('pointermove',e=>{
    if(!on||calm())return;const b=cv.getBoundingClientRect(),x=e.clientX-b.left,yy=e.clientY-b.top-head-y;
    if(px!==null&&Math.abs(yy)<46){const v=Math.max(-1.5,Math.min(1.5,-(e.clientY-py)*.05+Math.min(1,Math.abs(e.clientX-px)*.03)));push(x,v*(1-Math.abs(yy)/46))}
    px=e.clientX;py=e.clientY;
  },{passive:true});
  size();return{kick:v=>{av+=v}};
}
