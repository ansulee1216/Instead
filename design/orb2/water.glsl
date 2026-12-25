// no glass: the orb is the water, floating, and it grows
float rad(){return mix(.40,1.,pow(clamp(F,0.,1.),.42));}
float shape(vec3 p){float r=rad();vec3 q=vec3(squish(p.xy),p.z);float a=.021+.075*W;
 float d=length(q)-r+a*r*(sin(q.x*2.9/r+T*1.15)*sin(q.y*2.5/r-T*.95)+.7*sin(q.y*3.3/r+T*1.4+q.z*2.)*sin(q.z*2.7/r-T*.8)+.5*sin(q.x*2.1/r-q.y*2.4/r+T*.7));
 if(abs(P.z)>.002){vec3 c=vec3(P.xy*r,r*sqrt(max(.05,1.-dot(P.xy,P.xy))));vec3 e=p-c;d+=P.z*.26*r*exp(-dot(e,e)*4.5/(r*r));}return d;}
vec3 nrm(vec3 p){vec2 e=vec2(.012,-.012);return normalize(e.xyy*shape(p+e.xyy)+e.yyx*shape(p+e.yyx)+e.yxy*shape(p+e.yxy)+e.xxx*shape(p+e.xxx));}
void main(){
 vec2 u=(gl_FragCoord.xy*2.-R)/R.y*K;vec4 o=vec4(0);
 if(length(u)<1.45){vec3 p=vec3(u,1.4);float d=1.;
 for(int i=0;i<34;i++){d=shape(p);if(d<.003||p.z<-1.)break;p.z-=max(d*.8,.005);}
 if(d<.02){
  vec3 n=nrm(p);float nv=clamp(n.z,0.,1.),fr=.03+.97*pow(1.-nv,4.4);vec3 rr=refract(vec3(0,0,-1),n,.75);
  float r=rad(),t=.05;for(int i=0;i<12;i++){t+=max(-shape(p+rr*t)*.9,.01);}
  vec3 q=p+rr*t;vec2 m=(p+rr*t*.55).xy/r;
  vec3 c=silk(m*1.15,clamp((.95-m.y)/1.9,0.,1.));
  c=mix(vec3(.55,.85,1.),c,smoothstep(0.,.95*r,t));
  c+=vec3(.20,.50,.45)*pow(max(dot(n,normalize(vec3(.40,-.78,.42))),0.),2.6)*.85;
  c+=vec3(.25,.32,.25)*pow(max(dot(n,normalize(vec3(-.2,.75,.62))),0.),5.)*.45;
  o=gloss(c,1.,n,env(reflect(vec3(0,0,-1),n)),fr,1.);}
 }gl_FragColor=o;}
