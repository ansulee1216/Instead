// thick, soft glass bead with liquid inside
float wob(vec3 q){return (.016+.075*W)*(sin(q.x*2.6+T*1.3)*sin(q.y*2.3-T*1.05)+sin(q.z*2.9+T*.9)*sin(q.x*1.9-T*1.6)*.6);}
float shape(vec3 p){vec3 q=vec3(squish(p.xy),p.z);float d=length(q)-1.+wob(q);if(abs(P.z)>.002){vec3 c=vec3(P.xy,sqrt(max(.05,1.-dot(P.xy,P.xy))));vec3 e=p-c;d+=P.z*.24*exp(-dot(e,e)*4.5);}return d;}
vec3 nrm(vec3 p){vec2 e=vec2(.012,-.012);return normalize(e.xyy*shape(p+e.xyy)+e.yyx*shape(p+e.yyx)+e.yxy*shape(p+e.yxy)+e.xxx*shape(p+e.xxx));}
float surf(vec3 q,float l){return q.y-l-S*q.x-(.018+.10*W)*sin(q.x*2.4+T*1.7+q.z)-(.012+.06*W)*sin(q.z*3.1-T*1.3+q.x*1.3);}
void main(){
 vec2 u=(gl_FragCoord.xy*2.-R)/R.y*K;vec4 o=vec4(0);
 if(length(u)<1.4){vec3 p=vec3(u,1.35);float d=1.;
 for(int i=0;i<30;i++){d=shape(p);if(d<.003||p.z<-1.)break;p.z-=max(d*.85,.005);}
 if(d<.02){
  vec3 n=nrm(p);float nv=clamp(n.z,0.,1.),fr=.035+.965*pow(1.-nv,4.2);vec3 rr=refract(vec3(0,0,-1),n,.735);
  mat2 cam=rot(.27);vec3 q=vec3(squish(p.xy),p.z),r2=rr;q.yz=cam*q.yz;r2.yz=cam*r2.yz;
  float L=2.*max(.03,dot(r2,-normalize(q))),lv=(mix(-1.06,1.16,F)+.34*smoothstep(0.,.14,F)*(1.-F)*(1.-F)),aa=.02;
  float s0=surf(q*.93,lv),bodyc=smoothstep(aa,-aa,s0);
  float t=clamp(s0/max(-r2.y,.02),0.,4.);vec3 h=q*.93+r2*t;t+=surf(h,lv)/max(-r2.y,.05)*.7;h=q*.93+r2*t;
  float topc=(1.-bodyc)*smoothstep(.95,.90,length(h))*step(r2.y,-.01)*smoothstep(.0,.06,F);
  float th=mix(max(0.,L-t),L,bodyc);
  vec2 m=(q+r2*min(th,.9)*.55).xy;float dp=clamp((lv-m.y)/1.9,0.,1.);
  vec3 liq=silk(m*1.05,dp);liq+=vec3(.16,.46,.46)*pow(max(dot(n,normalize(vec3(.36,-.80,.40))),0.),3.)*.75;
  liq=mix(vec3(.62,.86,1.),liq,smoothstep(0.,.75,th));
  vec3 tp=mix(vec3(.50,.80,1.),vec3(.86,.96,1.),smoothstep(.35,.9,flow(h.xz*1.15)));tp=mix(tp,vec3(1.),smoothstep(.80,.93,length(h))*.55);
  liq+=vec3(.7,.8,.7)*exp(-max(-s0,0.)*26.)*bodyc*.55;
  float lo=max(bodyc,topc);vec3 col=mix(tp,liq,bodyc);
  vec3 clear=mix(vec3(.93,.965,1.),vec3(.58,.77,1.),pow(1.-nv,2.));float ca=.34+.55*pow(1.-nv,1.7);
  o=gloss(mix(clear,col,lo),mix(ca,1.,lo),n,env(reflect(vec3(0,0,-1),n)),fr,lo);}
 }gl_FragColor=o;}
