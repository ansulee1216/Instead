// closest to Apple's glass: a clear lens that bends whatever is under it
// q: where the water is. m: the same point seen through the glass, used for color only, so the surface stays level to the edge
float sm(float a,float b,float k){float h=clamp(.5+.5*(b-a)/k,0.,1.);return mix(b,a,h)-k*h*(1.-h);}
vec3 fluid(vec2 q,vec2 m,out float a){
 float lv=mix(-1.06,1.10,F)+.16*smoothstep(0.,.14,F)*(1.-F)*(1.-F);
 float cw=sqrt(max(.0004,1.-min(lv*lv,.9996))),s=sqrt(max(0.,1.-q.x*q.x/(cw*cw)))*smoothstep(.02,.35,cw);
 float w=.012+.022*W,x=sqrt(q.x*q.x+.018),rp=D.z*.085*cos(x*7.2-J*10.5)*exp(-J*2.2-x*1.3)*smoothstep(0.,.05,J);
 float f=lv-.060*s+S*q.x+(w*sin(q.x*2.1+T*1.05)+rp)*s;
 float b=lv+.060*s+S*q.x+(w*sin(q.x*1.8-T*.85+2.2)+rp*.6)*s;
 float dr=length((q-vec2(0.,D.x))*vec2(1.12,.92))-D.y,sf=q.y-f;if(D.y>.004)sf=sm(sf,dr,.13);
 float dp=clamp((f-m.y)/1.7,0.,1.);
 vec3 c=silk(m*vec2(1.,1.1),dp);
 c+=vec3(.40,.55,.55)*exp(-max(-sf,0.)*11.)*.55;
 c+=vec3(.34,.42,.30)*ring(length(q-vec2(0.,lv)));
 float af=smoothstep(.010,-.010,sf),ab=smoothstep(.010,-.010,q.y-b);
 if(D.y>.004){vec2 h=(q-vec2(0.,D.x))/D.y;c=mix(c,vec3(.12,.50,1.),smoothstep(.2,1.,length(h))*step(0.,q.y-f)*.75);c+=vec3(.9)*exp(-dot(h-vec2(-.32,.38),h-vec2(-.32,.38))*9.)*step(0.,q.y-f);}
 vec3 bc=mix(vec3(.80,.93,1.),vec3(.58,.84,1.),clamp((b-q.y)*8.,0.,1.));
 a=max(af,ab*.86);return mix(bc,c,af);}
void main(){
 vec2 u=(gl_FragCoord.xy*2.-R)/R.y*K,p=squish(u);float th=atan(p.y,p.x);
 float wb=1.+(.0025+.008*W)*sin(th*2.+T*1.1);
 if(abs(P.z)>.002){vec2 e=normalize(P.xy+1e-4);wb-=P.z*.022*exp(-pow(acos(clamp(dot(normalize(p+1e-5),e),-1.,1.)),2.)*2.2)*smoothstep(.2,.9,length(P.xy));}
 float r=length(p)/wb,aa=K*2.4/R.y,cov=smoothstep(1.+aa*.5,1.-aa*.5,r);vec4 o=vec4(0);
 if(cov>.001){
  vec2 q=p/wb;float e=smoothstep(.60,1.,r),bend=pow(e,2.4);vec2 dir=q/max(r,1e-4);
  float a1,a2,a3;vec3 c1=fluid(q,q-dir*bend*.50,a1),c2=fluid(q,q-dir*bend*.58,a2),c3=fluid(q,q-dir*bend*.66,a3);
  vec3 c=vec3(c1.r,c2.g,c3.b);float la=a2;
  vec3 gl=mix(vec3(.945,.972,1.),vec3(.80,.895,1.),bend+.25*smoothstep(.4,-1.,q.y));float ga=.62+.30*bend;
  vec3 k=mix(gl,c,la);float al=mix(ga,1.,la);
  k=mix(k,mix(vec3(.50,.70,.98),vec3(.02,.20,.80),la),pow(e,4.)*.38);
  float ln=dot(dir,normalize(vec2(-.58,.81)));float ri=smoothstep(.925,.975,r)*smoothstep(1.002,.985,r);
  float rim=ri*(.18+.95*pow(max(ln,0.),2.2)+.75*pow(max(-ln,0.),3.));
  float r2=smoothstep(.80,.90,r)*smoothstep(.965,.90,r)*(.38*pow(max(ln,0.),2.)+.34*pow(max(-ln,0.),2.4));
  float sh=clamp(rim+r2*.8+.62*arc(th,r,2.12,.80,.050,.95)+.30*arc(th,r,-.95,.845,.035,.8)+.26*exp(-dot(q-vec2(-.28,.45),q-vec2(-.28,.45))*4.5),0.,1.);k=mix(k,vec3(1.),sh);al+=(1.-al)*sh;
 k=mix(k,vec3(1.),G*.6);o=vec4(k*al,al)*cov;}
 gl_FragColor=o;}
