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
 }gl_FragColor=o;}
