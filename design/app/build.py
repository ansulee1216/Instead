import re,json,shutil,os,sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))) # the design folder
sys.path.insert(0,ROOT)
os.chdir(ROOT)
shutil.rmtree('/tmp/instead-project',True); shutil.copytree('project','/tmp/instead-project')
SRC=open('gen2.py').read(); SRC=SRC[:SRC.index("rows=[('Getting started'")]
for n in ['Main','HowItWorks','SignIn','LockScreen','Craving','CravingDone','Help']: shutil.copy(f'project/{n}.dc.html','app/src/')
exec(SRC)
R='app/src/'
exec("def scr(name,title,body,bg='#ffffff',logic=PLAIN,time='9:41',sb='#141b2b',css=''):\n    S[name]=title; h=HEAD0.replace('summary{list-style:none',css+'summary{list-style:none',1); open('app/src/'+name+'.dc.html','w').write(h.replace('%s',title,1).replace('%s',bg,1)+bar(sb,time)+body.replace('{{ orbSrc }}','{{ still }}')+FOOT.replace('%s','',1))")
# ---- screens whose numbers now come from the person using it
CHIP='<button type="button" onClick="{{ skip }}" style="height: 36px; padding: 0 14px; border: 0; border-radius: 999px; background: #eaf2ff; font-size: 14px; font-weight: 500; color: #0a4fe0">Skip ahead</button>'
scr('Today','Today',nav(LOGO,If('demo',CHIP)+lnk('Help','Get help'))+AT(196,106)+
 If('ask',col(322,h1(ln('How many','drinks today?'),38,'center')+'<div style="margin-top: 18px">'+stepper('down','up','{{ n }}','Drinks today',68)+'</div>'+act(hbtn('save','Save',pad=60),22),'center'))+
 If('askq',col(352,h1(ln('Did you stay','alcohol-free today?'),36,'center')+act('<div style="display: flex; gap: 14px">'+hbtn('yes','Yes, I did',pad=30)+hbtn('no','I had a drink',QUIET)+'</div>'),'center'))+
 If('good',col(352,h1('{{ head }}',42,'center')+p('{{ sub }}',10,19,al='center')+If('can',act(hbtn('again','Change answer',QUIET),26))+If('done',act('',14)),'center'))+
 If('over',col(352,h1('Thanks for being honest.',30,'center','white-space: nowrap')+p('You keep everything you’ve earned.',10,18,al='center')+act(hbtn('again','Change answer',QUIET),26),'center'))+strip(636)+HINT)
scr('CatchUp','Catch up',nav(LOGO,'<span style="font-size: 15px; color: #56607a">{{ count }}</span>')+AT(176,104)+
 If('ask',col(306,'<div style="animation: {{ slide }} .4s cubic-bezier(.2,.8,.3,1)">'+h1('How many drinks<span style="display: block">{{ day }}?</span>',38,'center')+'</div><div style="margin-top: 22px">'+stepper('down','up','{{ n }}','Drinks that day',72)+'</div><div style="display: flex; flex-direction: column; align-items: center; margin-top: 26px">'+hbtn('next','{{ label }}',pad=58)+'<div style="height: 52px; padding-top: 6px">'+If('canBack',tbtn('prev','Previous day'))+'</div></div>'))+
 If('done',col(352,h1('All caught up.',42,'center')+p('{{ result }}',12,19,al='center')+'<div style="display: flex; flex-direction: column; align-items: center; margin-top: 28px">'+hbtn('finish','Done',pad=56)+tbtn('restart','Start over')+'</div>'))+strip(660)+'<p style="position: absolute; left: 24px; right: 24px; top: 742px; margin: 0; text-align: center; font-size: 16px; color: #56607a">{{ hint }}</p>\n',css=NEXT)
layer=lambda k,x:f'<div style="position: absolute; z-index: 2; left: 24px; right: 24px; top: 470px; display: flex; flex-direction: column; align-items: center; opacity: {{{{ {k}Op }}}}; visibility: {{{{ {k}Vis }}}}; transform: {{{{ {k}Y }}}}; transition: opacity .4s ease, visibility .4s, transform .7s cubic-bezier(.2,.8,.2,1)">{x}</div>\n'
num2=f'<span role="img" aria-label="{{{{ total }}}} liters in total" style="position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; color: #ffffff; pointer-events: none; opacity: {{{{ numOp }}}}; filter: {{{{ numBlur }}}}; transform: {{{{ numSc }}}}; transition: {{{{ numTr }}}}">{roll("{{ size }}")}<span style="position: relative; margin-top: {{{{ gap }}}}; font-size: 17px; font-weight: 500; opacity: .92">liters in total</span></span>'
scr('GoodWeek','A good week','<div aria-hidden="true" style="position: absolute; left: -35px; top: 34px; width: 460px; height: 460px; border-radius: 50%; background: radial-gradient(closest-side, rgba(64,146,255,.30), rgba(120,184,255,.12) 62%, rgba(150,200,255,0)); opacity: {{ glow }}; transition: opacity .9s ease"></div>\n'+f'<div style="position: absolute; z-index: 3; left: 65px; top: 134px">{orb(260,num2)}</div>\n'+
 layer('full',h1('You did it.',50,'center')+p('{{ sub }}',12,20,al='center')+'<div style="margin-top: 40px">'+hbtn('go','{{ give }}',pad=46)+'</div>'+If('ask',tbtn('later','Not now')))+
 layer('done',h1('<span style="display: block; white-space: nowrap">You gave {{ liters }} liters</span><span style="display: block">this week.</span>',40,'center')+p('We send it to charity: water on {{ sent }}.',16,17,al='center')+'<div style="display: flex; flex-direction: column; align-items: center; gap: 6px; margin-top: 34px">'+hbtn('next','Continue',pad=54)+under('See my orb','MyOrb')+'</div>'))
card2=f'<sc-for list="{{{{ cards }}}}" as="k" hint-placeholder-count="3"><button type="button" onClick="{{{{ k.open }}}}" style="flex: none; scroll-snap-align: center; box-sizing: border-box; width: 270px; height: 332px; padding: 24px 0 0; border: 0; border-radius: 36px; direction: ltr; display: flex; flex-direction: column; align-items: center; color: #141b2b; background: #f2f7ff"><span style="position: relative; flex: none; display: block; width: 146px; height: 146px; pointer-events: none"><span ref="{{{{ k.orb }}}}" style="position: absolute; inset: 0; display: block"><img src="{{{{ k.src }}}}" alt="" style="position: absolute; left: -20%; top: -20%; width: 140%; height: 140%; display: block; transition: opacity .3s"><canvas aria-hidden="true" style="position: absolute; left: -20%; top: -20%; width: 140%; height: 140%; display: block; transition: opacity .3s; opacity: 0"></canvas></span></span><span style="margin-top: 14px; font-size: 21px; font-weight: 600; letter-spacing: -0.03em">{{{{ k.name }}}}</span><span style="margin-top: 2px; font-size: 15px; color: #56607a">{{{{ k.dates }}}}</span><span style="display: flex; gap: 7px; margin-top: 18px"><sc-for list="{{{{ k.dots }}}}" as="x"><span style="display: grid; place-items: center; width: 24px; height: 24px; box-sizing: border-box; border-radius: 50%; background: {{{{ x.bg }}}}; border: {{{{ x.bd }}}}"><sc-if value="{{{{ x.t }}}}">{(TK%"#fff").replace("17","13")}</sc-if></span></sc-for></span><span style="margin-top: 14px; font-size: 15px; color: #56607a">{{{{ k.cap }}}}</span></button></sc-for>'
scr('Progress','Progress',nav('<h1 style="margin: 0; font-size: 34px; font-weight: 600; letter-spacing: -0.045em">Your weeks</h1>',If('many',lnk('AllWeeks','See all','#0a4fe0')))+
 f'<div role="region" tabindex="0" onScroll="{{{{ slide }}}}" aria-label="Weeks, newest first" style="position: absolute; z-index: 2; left: 0; right: 0; top: 124px; display: flex; gap: 12px; direction: rtl; overflow-x: auto; scroll-snap-type: x mandatory; box-sizing: border-box; padding: 0 60px">{card2}</div>\n'+
 If('many','<p style="position: absolute; left: 24px; right: 24px; top: 470px; margin: 0; text-align: center; font-size: 15px; color: #56607a">Swipe for past weeks</p>')+col(520,stats('{{ saved }}','{{ days }}','{{ liters }} liters')))
a=open('project/AllWeeks.dc.html').read()
MB2=MB
scr('AllWeeks','Every week',nav(back('Progress'))+'<div style="position: absolute; z-index: 2; left: 0; right: 0; top: 104px; bottom: 0; overflow-y: auto; box-sizing: border-box; padding: 4px 24px 116px">'+h1('{{ title }}',42)+p('{{ good }}',8,18)+
 '<sc-for list="{{ months }}" as="m"><h2 style="margin: 34px 0 14px; font-size: 19px; font-weight: 600; letter-spacing: -0.025em">{{ m.name }}</h2><div style="display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 14px 8px"><sc-for list="{{ m.weeks }}" as="w"><button type="button" onClick="{{ w.open }}" aria-label="{{ w.label }}" style="display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 0; border: 0; background: none; font-size: 14px; color: #56607a"><span style="position: relative; display: block; width: 58px; height: 58px"><img src="{{ w.src }}" alt="" loading="lazy" style="position: absolute; left: -11.6px; top: -11.6px; display: block; width: 81.2px; height: 81.2px"></span>{{ w.n }}</button></sc-for></div></sc-for></div>\n')
w=open('app/src/Week.dc.html').read() if os.path.exists('app/src/Week.dc.html') else ''
scr('Week','One week',nav(back('Progress'))+f'<div style="position: absolute; z-index: 3; left: 135px; top: 84px">{orb(120)}</div>\n'+col(226,h1('Week {{ no }}',36,'center')+p('{{ sum }}',6,16,al='center')+
 f'<div style="margin-top: 16px"><sc-for list="{{{{ days }}}}" as="d"><div style="display: flex; align-items: center; justify-content: space-between; height: 58px; border-bottom: {LINE}; font-size: 17px"><button type="button" onClick="{{{{ d.pick }}}}" aria-expanded="{{{{ d.on }}}}" style="flex: 1; display: flex; align-items: center; justify-content: space-between; height: 58px; padding: 0; border: 0; background: none; color: #141b2b"><span style="display: flex; align-items: center; gap: 14px"><span style="width: 16px; height: 16px; box-sizing: border-box; border-radius: 50%; background: {{{{ d.bg }}}}; border: {{{{ d.bd }}}}; transition: background .3s"></span>{{{{ d.n }}}}</span><span style="color: #56607a">{{{{ d.t }}}}</span></button><sc-if value="{{{{ d.on }}}}"><span style="display: flex; align-items: center; gap: 6px"><button type="button" onClick="{{{{ d.down }}}}" aria-label="Fewer drinks" style="{MB}">−</button><span aria-live="polite" style="width: 30px; text-align: center; font-size: 21px; font-weight: 600">{{{{ d.c }}}}</span><button type="button" onClick="{{{{ d.up }}}}" aria-label="More drinks" style="{MB}">+</button></span></sc-if></div></sc-for></div>'))
numO=f'<span style="position: absolute; inset: 0; display: {{{{ show }}}}; flex-direction: column; align-items: center; justify-content: center; color: #ffffff; pointer-events: none"><span style="font-size: {{{{ size }}}}; line-height: 1; font-weight: 600; letter-spacing: -0.055em; text-shadow: 0 2px 14px rgba(0,30,130,.45)">{{{{ given }}}}</span><span style="margin-top: 4px; font-size: 20px; font-weight: 500; text-shadow: 0 1px 8px rgba(0,30,130,.5)">liters</span></span>'
scr('MyOrb','My Orb',nav(back('You'),'<span style="width: 44px"></span>')+'<h1 style="position: absolute; z-index: 3; left: 0; right: 0; top: 69px; margin: 0; text-align: center; font-size: 18px; font-weight: 600; letter-spacing: -0.02em">My Orb</h1>\n'+f'<div style="position: absolute; z-index: 3; left: 45px; top: 134px">{orb(300,numO)}</div>\n'+
 '<p style="position: absolute; left: 24px; right: 24px; top: 494px; margin: 0; text-align: center; font-size: 16px; color: #56607a; opacity: {{ tip }}; transition: opacity .5s">{{ hint }}</p>\n'+col(540,f'<div style="border-top: {LINE}">'+row('Full orbs','{{ orbs }}',big=True,H=62)+row('Water for one person','{{ water }}',big=True,H=62)+row('Next donation','{{ sent }}','Water',True,big=True,H=62)+'</div>'))
def plan2(k,n,pr,items,catch=''):
    x=plan(n,pr,items,False,catch); i=x.index('</h2>')+5; x=x[:i]+If(k+'On','<span style="padding: 5px 12px; border-radius: 99px; background: #e8f1ff; font-size: 14px; font-weight: 500; color: #0a4fe0">Your plan</span>')+x[i:]
    x=x.replace('inset 0 0 0 1.5px #c3cde0','{{ '+k+'Ring }}',1); return x.replace('</section>',If(k+'Off',f'<button type="button" onClick="{{{{ {k} }}}}" style="width: 100%; height: 50px; margin-top: 18px; border: 0; border-radius: 999px; font-size: 17px; font-weight: 500; {QUIET}">Switch to {n}</button>')+'</section>')
i=SRC.index("scr('Plans'"); j=SRC.index('def pv(',i)
s=SRC[i:j]; s=re.sub(r"\bplan\('Free'","plan2('free','Free'",s); s=re.sub(r"\bplan\('Plus'","plan2('plus','Plus'",s); s=re.sub(r"\bplan\('Impact'","plan2('impact','Impact'",s); s=s.replace(',True,CATCH',',CATCH').replace(',hot=True','').replace(',False,CATCH',',CATCH'); print(s[:900]); exec(s)
# ---- templates out
IMG={**{i:f'img/orb{k}.webp' for k,i in enumerate(IDS)},'cc758f44d39ae991f529fbae08c19eae':'img/orb-deep.webp','74deaf7df7bdf558b3a176ae1f6708ca':'img/deep.jpg'}
for k in range(8): shutil.copy(f'orb2/b{k}.webp',f'../app/img/orb{k}.webp')
shutil.copy('orb2/b7d.webp','../app/img/orb-deep.webp'); # ../app/img/sea.jpg is a still of the live water
names='Main HowItWorks SignIn Goal CutBack Spend Why Reminder FirstWeek LockScreen Today CatchUp GoodWeek Craving CravingDone Help Progress AllWeeks Week Water You MyOrb Plans Privacy DeleteAccount Paywall'.split()
T={};css=set();SEA={}
for n in names:
    f='app/src/' if os.path.exists(f'app/src/{n}.dc.html') else 'project/'
    s=open(f'{f}{n}.dc.html').read()
    for k in re.findall(r'@keyframes \w+\{(?:[^{}]*\{[^{}]*\})+\}',s): css.add(k)
    b=s[s.index('</helmet>')+9:s.index('</x-dc>')]
    b=b[b.index('background: #0d1322"></div>\n')+28:]; b=b[:b.rstrip().rindex('</div>',0,b.rstrip().rindex('</div>'))]
    b=re.sub(r'<nav aria-label="Main".*?</nav>\n?','',b,flags=re.S)
    m=re.search(r'<img src="/_blob/\w+" alt="" style="position: absolute; left: 0; top: (\d+)px; width: 390px; height: 382px">\n?(?:<div style="position: absolute; left: 0; right: 0; bottom: 0;[^"]*linear-gradient[^"]*"></div>\n?)?',b)
    if m: SEA[n]=int(m[1]); b=b.replace(m[0],'')
    b=re.sub(r'<img src="/_blob/(?:74dea|de77c87e)\w*"[^>]*>','',b)
    b=re.sub(r'/_blob/(\w+)',lambda m:IMG.get(m[1],'img/sea.jpg'),b)
    T[n]=b.strip()
SEA['Main']=504; assert 'Skip the' in T['Main'] and '<img' not in T['Main']; print('MAIN',T['Main'][:260])
def rp(n,a,b,c=1):
    assert T[n].count(a)>=1,(n,a); T[n]=T[n].replace(a,b)
for n in ['Goal','CutBack','Spend','Why','Reminder']:
    m=re.search(r'<span style="display: flex; align-items: center; gap: 9px[^>]*>\d of 4<span.*?</span></span>',T[n]); assert m,n; T[n]=T[n].replace(m[0],If('setup',m[0]))
for n in ['Spend','Why','Reminder']:
    m=re.search(r'<a [^>]*>Skip</a>',T[n]); T[n]=T[n].replace(m[0],If('setup',m[0]))
assert '{{ note }}' in T['FirstWeek']
rp('CutBack','>Continue</a>','>{{ next }}</a>'); rp('Spend','>Next</a>','>{{ next }}</a>'); rp('Why','>Next</a>','>{{ next }}</a>'); rp('Reminder','>Turn on reminders</a>','>{{ next }}</a>')
rp('SignIn','<input type="checkbox"','<input type="checkbox" onChange="{{ age }}"'); rp('SignIn','I’m 18 or older.</label>','I’m 18 or older.</label><p role="alert" style="margin: 0; font-size: 16px; color: #a3214a">{{ err }}</p>')
T['Why']=re.sub(r'(<textarea [^>]*)>.*?</textarea>',r'\1 onInput="{{ type }}" placeholder="Better sleep, clearer mornings">{{ why }}</textarea>',T['Why'],flags=re.S)
m=re.search(r'<div style="margin-top: 52px;.*?Better sleep, clearer mornings</span></div>',T['Craving'],re.S); T['Craving']=T['Craving'].replace(m[0],If('has',m[0].replace('Better sleep, clearer mornings','{{ why }}')))
rp('LockScreen','Friday, January 8','{{ date }}'); rp('LockScreen','>9:00</div>','>{{ time }}</div>'); rp('LockScreen','On track','No drinks today'); rp('LockScreen','Not today','I had a drink')
T['LockScreen']=re.sub(r'<span style="flex: none; width: 42px[^>]*></span>','<span style="flex: none; position: relative; width: 42px; height: 42px; border-radius: 11px; background: linear-gradient(#ffffff, #dcebff); box-shadow: inset 0 0 0 1px rgba(16,48,120,.12)"><img src="img/orb7.webp" alt="" style="position: absolute; left: 0; top: 0; width: 42px; height: 42px"></span>',T['LockScreen'])
rp('Water','>220 liters<','>{{ mine }}<'); rp('Water','>February 1<','>{{ sent }}<'); rp('Water','aria-label="41,745"','aria-label="{{ all }}"')
for n in ['You','DeleteAccount']:
    rp(n,'Week 5 on Plus','{{ status }}'); rp(n,'>7 a week<','>{{ goal }}<'); rp(n,'>9:00 PM<','>{{ remind }}<'); rp(n,'220 liters given','{{ given }}'); rp(n,'>Plus</span>','>{{ plan }}</span>'); rp(n,'>$35</span>','>{{ spend }}</span>'); rp(n,'CutBack.dc.html','Goal.dc.html')
rp('Paywall','Your four free weeks gave 220 liters.','{{ gave }}')
T['Paywall']=re.sub(r'<a href="You\.dc\.html"([^>]*)>\{\{ label \}\}</a>',r'<button type="button" onClick="{{ buy }}"\1>{{ label }}</button>',T['Paywall']); assert 'buy' in T['Paywall']
T['Paywall']=T['Paywall'].replace('<button type="button" onClick="{{ buy }}" style="','<button type="button" onClick="{{ buy }}" style="border: 0; ')
from skin import skin,CSS
T={k:skin(v) for k,v in T.items()}
SEA.update({'Craving':-60,'Water':-60,'LockScreen':-60})
assert not any('sea.jpg' in v for v in T.values()) and all(k in SEA for k in('Main','HowItWorks','SignIn','CravingDone')); print('SEA',SEA)
open('../app/screens.js','w').write('// The look of each screen, straight from the design. {{ }} marks what app.js fills in.\nconst SCREENS = '+json.dumps(T,ensure_ascii=False,indent=1)+';\nconst SEA_AT = '+json.dumps(SEA)+';\n')
e=open('orb2/engine.js').read()
def er(a,b):
    global e
    assert a in e,a; e=e.replace(a,b,1)
er("if (this.live) light(); go(); return o;","o.soon = setTimeout(() => { light(); o.wake(); }, 430); return o;")
er("const first = () => { light(); o.wake(); };","const first = () => { if (gl) o.wake(); };")
er("T = 9,","T = 9.3,"); er("Math.sin(T * 0.8) * 3","Math.sin((T - 9.3) * 0.8) * 3"); er("o.stop = () => {","o.stop = () => { clearTimeout(o.soon);")
if 'if (gl || dead) return;' in e: pass
open('../app/orb.js','w').write("// The orb: seven drops drawn as real liquid, with weight and drag.\nconst ORBS = Array.from({ length: 8 }, (_, i) => 'img/orb' + i + '.webp');\nconst SHADE = `"+open('orb2/common.glsl').read().strip()+'\n'+open('orb2/drops.glsl').read().strip()+"`;\nclass OrbScreen extends Screen {\nRES = 2; KIND = 'drops'; SHADE = SHADE; ORBS = ORBS;\n"+e+"\n}\nclass Rolling extends OrbScreen {\n"+ROLL+"\n}\n")
open('../app/motion.css','w').write('\n'.join(sorted(css))+'\n'+CSS)
# react.js and react-dom.js are React's own files, kept in ../app
print(SEA,{n:sorted(set(re.findall(r'\{\{ ([^}]+) \}\}',t))) for n,t in T.items() if n in('Plans','You','Water','CutBack','Spend','Today')}, [ (n,h) for n,t in T.items() for h in re.findall(r'href="(\w+)\.dc',t) if h not in T])

shutil.rmtree('project'); shutil.copytree('/tmp/instead-project','project') # the build scribbles on the designs, so put them back
