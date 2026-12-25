precision highp float;uniform vec2 R,V;uniform float T,F,S,W,G,K;uniform vec3 P,D;uniform float J;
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
