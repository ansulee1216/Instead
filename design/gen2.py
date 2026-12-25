import re,json
src=open('gen_v1.py').read()
exec(src[:src.index('# --- getting started')])
exec(src[src.index('def stepper'):src.index('def setup')])
IDS='4145505eedcc1af719569d3dc79ee77a 764610b379c67ba4baa8b684d68c6766 a3ce27dc6f3b5561f5e47283a62ff90e 8e4c93fcb744d55bd5f810f458ce281f 07a5002f24843bf62698fd90efb38bf7 d42b751b4af35707f6a1967c38cde0c1 3b291a567da6ea1b79dbac4f94ec6056 a45b18c5fe0372949f82d3ad363580a5'.split()
ORB=['/_blob/'+i for i in IDS]
ENG="RES = 2;\nKIND = 'drops';\nSHADE = `"+open('orb2/common.glsl').read().strip()+'\n'+open('orb2/drops.glsl').read().strip()+'`;\nORBS = '+json.dumps(ORB)+';\n'+open('orb2/engine.js').read()
HEAD0=HEAD
S={}
def scr(name,title,body,bg='#ffffff',logic=PLAIN,time='9:41',sb='#141b2b',css=''):
    m=re.search(r'fill: (\d)',logic)
    if m: body=body.replace('{{ orbSrc }}','/_blob/cc758f44d39ae991f529fbae08c19eae' if 'DEEP = true' in logic else ORB[int(m[1])])
    S[name]=title; h=HEAD0.replace('summary{list-style:none','div{scrollbar-width:none}div::-webkit-scrollbar{display:none}\n'+css+'summary{list-style:none',1)
    open(R+name+'.dc.html','w').write(h.replace('%s',title.split('. ',1)[-1],1).replace('%s',bg,1)+bar(sb,time)+body+FOOT.replace('%s',logic,1))
LINE='1px solid rgba(16,48,120,.13)'
def oimg(i,s,extra=''):
    w=round(s*1.4,1); m=round(s*.2,1)
    return f'<span style="position: relative; flex: none; display: block; width: {s}px; height: {s}px; {extra}"><img src="{ORB[i]}" alt="" style="position: absolute; left: -{m}px; top: -{m}px; display: block; width: {w}px; height: {w}px"></span>'
def orb(s,inner='',alt='{{ orbAlt }}',src='{{ orbSrc }}'):
    fill='position: absolute; left: -20%; top: -20%; width: 140%; height: 140%; display: block; pointer-events: none; transition: opacity .3s'
    return f'<div style="position: relative; flex: none; width: {s}px; height: {s}px"><div aria-hidden="true" style="position: absolute; left: 8%; right: 8%; bottom: -10%; height: 26%; border-radius: 50%; background: radial-gradient(closest-side, rgba(30,100,255,.16), rgba(30,100,255,0))"></div>\n<div ref="{{{{ orbRef }}}}" style="position: absolute; inset: 0; cursor: grab; touch-action: none; user-select: none; -webkit-user-select: none; -webkit-touch-callout: none"><img src="{src}" alt="{alt}" draggable="false" style="{fill}"><canvas aria-hidden="true" style="{fill}; opacity: 0"></canvas>{inner}</div></div>\n'
def cls(state,vals,extra='',live=False): return f"live = {'true' if live else 'false'};\nstate = {state};\n{extra}\n{ENG}renderVals() {{\nconst s = this.state;\n{vals}\n}}"
ORBV="orbRef: this.orbRef, orbAlt: 'Orb, ' + s.fill + ' of 7 days full',"
IC={'today':'<path d="M12 3.2c3.4 4 5.8 7 5.8 10.2a5.8 5.8 0 0 1-11.6 0C6.200 10.200 8.600 7.200 12 3.200Z"></path><path d="m9.400 13.400 1.900 1.900 3.400-3.700"></path>',
'progress':'<circle cx="6.500" cy="6.500" r="3"></circle><circle cx="17.500" cy="6.500" r="3"></circle><circle cx="6.500" cy="17.500" r="3"></circle><circle cx="17.500" cy="17.500" r="3"></circle>',
'you':'<circle cx="12" cy="8" r="4"></circle><path d="M4.500 20.500c.8-4 3.800-6 7.500-6s6.700 2 7.500 6"></path>',
'goal':'<path d="M5.500 21V4M5.500 4.500h11.700l-2.400 4 2.400 4H5.500"></path>',
'bell':'<path d="M6 16.500V11a6 6 0 0 1 12 0v5.500l1.500 2h-15l1.500-2ZM10 21h4"></path>',
'help':'<path d="M4 6.500a2.500 2.500 0 0 1 2.500-2.500h11A2.500 2.500 0 0 1 20 6.500v7a2.500 2.500 0 0 1-2.500 2.500H11l-4.500 4v-4A2.500 2.500 0 0 1 4 13.500Z"></path>',
'plan':'<rect x="3.500" y="5.500" width="17" height="13" rx="2.500"></rect><path d="M3.500 10h17"></path>',
'heart':'<path d="M12 20S4 15.200 4 9.300A4.300 4.300 0 0 1 12 7.200a4.300 4.300 0 0 1 8 2.100C20 15.200 12 20 12 20Z"></path>',
'money':'<circle cx="12" cy="12" r="8.500"></circle><path d="M14.800 9.300c-.5-1-1.500-1.500-2.800-1.500-1.600 0-2.800.8-2.800 2.100 0 2.900 5.700 1.300 5.700 4.200 0 1.300-1.200 2.100-2.900 2.100-1.400 0-2.500-.6-3-1.600M12 6.300v11.400"></path>',
'lock':'<rect x="5" y="10.500" width="14" height="10" rx="2.500"></rect><path d="M8 10.500V8a4 4 0 0 1 8 0v2.500"></path>',
'out':'<path d="M10 4H6.500A2.500 2.500 0 0 0 4 6.500v11A2.500 2.500 0 0 0 6.500 20H10M15 8l4 4-4 4M19 12H9.500"></path>',
'bin':'<path d="M4.500 7h15M9.500 7V4.500h5V7M6.500 7l.8 13h9.400l.8-13"></path>'}
def ic(k,s=24,w=1.7): return f'<svg aria-hidden="true" width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" style="flex: none">{IC[k]}</svg>'
def tabs(n):
    o='<nav aria-label="Main" style="position: absolute; z-index: 4; left: 50%; bottom: 26px; transform: translateX(-50%); display: flex; padding: 5px; border-radius: 999px; background: linear-gradient(180deg, rgba(226,238,255,.50), rgba(188,213,255,.40)); -webkit-backdrop-filter: blur(14px) saturate(190%); backdrop-filter: blur(14px) saturate(190%); box-shadow: inset 0 1.5px 1px rgba(255,255,255,.95), inset 1.5px 0 1px rgba(255,255,255,.6), inset -1.5px 0 1px rgba(255,255,255,.6), inset 0 -1.5px 1px rgba(255,255,255,.85), inset 0 -8px 14px rgba(64,132,255,.14), 0 0 0 1px rgba(44,108,228,.17), 0 14px 32px rgba(24,78,200,.20), 0 3px 8px rgba(24,78,200,.08); font-size: 17px; font-weight: 500">\n'
    for i,t in enumerate(('Today','Progress','You')):
        on='background: linear-gradient(180deg, #ffffff, rgba(255,255,255,.86)); box-shadow: inset 0 1px 1px #ffffff, inset 0 -5px 9px rgba(70,135,255,.12), 0 0 0 .5px rgba(44,108,228,.14), 0 4px 12px rgba(24,78,200,.18); color: #0a4fe0; font-weight: 600'
        o+=f'<a href="{t}.dc.html" style="display: flex; align-items: center; height: 48px; padding: 0 24px; border-radius: 999px; {on if i==n else "color: #0b2a6b"}">{t}</a>\n'
    return o+'</nav>\n'
def steps(n): return f'<span style="display: flex; align-items: center; gap: 9px; font-size: 15px; color: #56607a">{n} of 4{oimg([0,2,4,5,7][n],34)}</span>'
def under(t,h,c='#0a4fe0'): return f'<a href="{h}.dc.html" style="display: flex; align-items: center; justify-content: center; height: 44px; font-size: 17px; color: {c}">{t}</a>'

# week strip: driven by state so it can change
DAYS="['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']"
WEEKJS=f"week = (d, now) => {DAYS}.map((n, i) => ({{ n, tick: d[i] === 'g', bg: d[i] === 'g' ? '#0a5cff' : d[i] === 'd' ? '#cfdcf2' : '#ffffff', edge: i === now ? '0 0 0 2.5px #ffffff, 0 0 0 4.5px #06245f' : d[i] === 'o' ? 'inset 0 0 0 1.5px #b9c5dc' : 'none', w: i === now ? 700 : 500, c: i === now ? '#06245f' : '#56607a' }}));"
def strip(top): return f'<div style="position: absolute; z-index: 3; left: 22px; right: 22px; top: {top}px; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr))"><sc-for list="{{{{ week }}}}" as="d" hint-placeholder-count="7"><div style="display: flex; flex-direction: column; align-items: center; gap: 9px; font-size: 14px; font-weight: {{{{ d.w }}}}; color: {{{{ d.c }}}}">{{{{ d.n }}}}<span style="display: grid; place-items: center; width: 34px; height: 34px; border-radius: 50%; background: {{{{ d.bg }}}}; box-shadow: {{{{ d.edge }}}}; transition: background .35s"><sc-if value="{{{{ d.tick }}}}" hint-placeholder-val="{{{{ true }}}}">{TK%"#ffffff"}</sc-if></span></div></sc-for></div>\n'
def hbtn(k,t,s=BLUE,pad=28): return f'<button type="button" onClick="{{{{ {k} }}}}" style="display: flex; align-items: center; justify-content: center; box-sizing: border-box; height: 58px; padding: 0 {pad}px; border: 0; border-radius: 999px; font-size: 18px; font-weight: 500; white-space: nowrap; {s}">{t}</button>'
def tbtn(k,t): return f'<button type="button" onClick="{{{{ {k} }}}}" style="height: 44px; padding: 0 12px; border: 0; background: none; font-size: 17px; color: #0a4fe0">{t}</button>'
def If(k,inner,ph='true'): return f'<sc-if value="{{{{ {k} }}}}" hint-placeholder-val="{{{{ {ph} }}}}">{inner}</sc-if>'

# ---------- getting started (cover, how it works and sign in stay as they were)
KEEP={'Main':'Cover','HowItWorks':'How it works','SignIn':'Sign in','Craving':'Craving timer','CravingDone':'Craving passed','Help':'Get help','LockScreen':'Reminder on the lock screen'}
def card(h,t,d): return f'<a href="{h}.dc.html" style="display: flex; align-items: center; justify-content: space-between; box-sizing: border-box; height: 122px; padding: 0 26px; border-radius: 34px; {QUIET}"><span><span style="display: block; font-size: 27px; font-weight: 600; letter-spacing: -0.035em">{t}</span><span style="display: block; margin-top: 4px; font-size: 17px; color: #56607a">{d}</span></span>{GO.replace("8a97b3","0a4fe0")}</a>'
scr('Goal','Pick a goal',nav(back('SignIn'),steps(1))+col(158,h1(ln('What’s your','goal?'),42)+'<div style="display: flex; flex-direction: column; gap: 16px; margin-top: 44px">'+card('CutBack','Cut back','Drink less, at your own pace')+card('Spend','Quit','No alcohol at all')+'</div>')+
 '<p style="position: absolute; left: 24px; right: 24px; bottom: 44px; margin: 0; padding: 18px 20px; border-radius: 22px; background: #f3f7ff; font-size: 16px; line-height: 1.45; color: #3d4760"><b style="font-weight: 600; color: #141b2b">Drink a lot every day?</b> See a doctor before you stop. Stopping suddenly can be dangerous. <a href="Help.dc.html" style="text-decoration: underline">Get help</a></p>\n')
POP='@keyframes popA{0%{transform:scale(.93)}50%{transform:scale(1.035)}100%{transform:scale(1)}}@keyframes popB{0%{transform:scale(.93)}50%{transform:scale(1.035)}100%{transform:scale(1)}}\n@keyframes upA{from{opacity:0;transform:translateY(7px)}to{opacity:1;transform:none}}@keyframes upB{from{opacity:0;transform:translateY(7px)}to{opacity:1;transform:none}}\n'
def seg(k,t): return f'<button type="button" onClick="{{{{ {k} }}}}" aria-pressed="{{{{ {k}On }}}}" style="flex: 1 1 0; height: 48px; padding: 0; border: 0; border-radius: 999px; font-size: 17px; font-weight: 600; background: {{{{ {k}Bg }}}}; color: {{{{ {k}C }}}}; box-shadow: {{{{ {k}Sh }}}}">{t}</button>'
RB=f'display: grid; place-items: center; width: 60px; height: 60px; padding: 0 0 4px; border: 0; border-radius: 50%; font-size: 30px; line-height: 1; {QUIET}; visibility: {{{{ vis }}}}; opacity: {{{{ op }}}}; transform: {{{{ sc }}}}; transition: opacity .25s, transform .35s cubic-bezier(.3,1.2,.4,1)'
scr('CutBack','Cut back',nav(back('Goal'),steps(1))+col(120,h1(ln('What feels','right for you?'),40,'center')+f'<div role="group" aria-label="Weekly goal" style="display: flex; gap: 4px; margin-top: 28px; padding: 5px; border-radius: 999px; background: #eaf1fd">{seg("less","Less")}{seg("mod","Moderate")}{seg("cus","Custom")}</div>'+
 '<div aria-hidden="true" style="margin-top: 26px; text-align: center; font-size: 104px; line-height: 124px; animation: {{ pop }} .55s cubic-bezier(.3,1.2,.4,1)">{{ face }}</div>'+
 f'<div style="display: flex; align-items: center; justify-content: center; gap: 14px; margin-top: 12px"><button type="button" onClick="{{{{ down }}}}" aria-label="Fewer drinks" style="{RB}">−</button><output aria-live="polite" style="width: 132px; text-align: center; font-size: 88px; line-height: 88px; font-weight: 600; letter-spacing: -0.055em; animation: {{{{ pop }}}} .45s cubic-bezier(.3,1.2,.4,1)">{{{{ n }}}}</output><button type="button" onClick="{{{{ up }}}}" aria-label="More drinks" style="{RB}">+</button></div>'+
 '<p style="margin: 6px 0 0; text-align: center; font-size: 17px; color: #56607a">drinks a week</p>'+
 '<p style="margin: 20px 0 0; min-height: 78px; text-align: center; text-wrap: balance; font-size: 18px; line-height: 26px; color: #141b2b; animation: {{ rise }} .4s ease-out">{{ line }}</p>'+
 If('high','<button type="button" onClick="{{ open }}" style="align-self: center; height: 44px; padding: 0 10px; border: 0; background: none; font-size: 15px; color: #56607a; text-decoration: underline; text-underline-offset: 3px">Drink a lot every day? Read this first.</button>','false'))+
 foot(btn('Spend','Continue'))+
 If('note','<div style="position: absolute; z-index: 6; inset: 0; background: rgba(8,24,72,.38)"></div><div role="dialog" aria-modal="true" aria-labelledby="nt" style="position: absolute; z-index: 7; left: 10px; right: 10px; bottom: 10px; box-sizing: border-box; padding: 34px 26px 26px; border-radius: 42px; background: #ffffff; animation: upA .35s ease-out"><h2 id="nt" style="margin: 0; font-size: 28px; line-height: 1.15; font-weight: 600; letter-spacing: -0.04em">Go easy on yourself.</h2><p style="margin: 14px 0 0; font-size: 17px; line-height: 1.5; color: #3d4760">If you drink a lot every day, talk to a doctor before you stop all at once. Your body may need time to adjust, and stopping suddenly can be dangerous.</p><p style="margin: 12px 0 26px; font-size: 17px; line-height: 1.5; color: #3d4760">They can help you do it safely, and they’ll be glad you asked.</p>'+hbtn('close','Got it').replace('display: flex;','display: flex; width: 100%;',1)+'<div style="height: 6px"></div>'+under('Find help','Help')+'</div>','false'),
 css=POP,logic='''state = { mode: 'mod', n: 7, k: 0, note: false };
set(n, mode) { this.setState({ n, mode, k: this.state.k + 1 }); }
renderVals() {
const s = this.state, m = s.mode, n = s.n, i = n < 5 ? 0 : n < 10 ? 1 : n < 15 ? 2 : 3;
const on = (k) => ({ [k + 'On']: m === k, [k + 'Bg']: m === k ? '#ffffff' : 'transparent', [k + 'C']: m === k ? '#0a4fe0' : '#4a5570', [k + 'Sh']: m === k ? '0 3px 10px rgba(20,70,170,.16)' : 'none' });
return {
...on('less'), ...on('mod'), ...on('cus'), n,
less: () => this.set(4, 'less'), mod: () => this.set(7, 'mod'), cus: () => this.set(n, 'cus'),
down: () => { if (n > 1) this.set(n - 1, 'cus'); }, up: () => { if (n < 40) this.set(n + 1, 'cus'); },
face: ['😌', '😊', '😄', '😮'][i],
line: ['Nice and light. Easy does it.', 'Moderate drinking, like a night out with friends.', 'Up for a proper long night with your buds? Or a few moderate drinks throughout the week?', 'Whoa, getting a little high up with the drinks? We could try cutting back over time!'][i],
pop: s.k % 2 ? 'popA' : 'popB', rise: i % 2 ? 'upA' : 'upB',
vis: m === 'cus' ? 'visible' : 'hidden', op: m === 'cus' ? 1 : 0, sc: m === 'cus' ? 'scale(1)' : 'scale(.9)',
high: n > 14, note: s.note, open: () => this.setState({ note: true }), close: () => this.setState({ note: false }),
};
}''')
def setup(name,title,n,prev,nxt,body,logic=PLAIN,label='Next',css='',top=126):
    scr(name,title,nav(back(prev),steps(n))+col(top,body)+foot(btn(nxt,label)+under('Skip',nxt),24),logic=logic,css=css)
setup('Spend','Weekly spending',2,'Goal','Why',h1(ln('What do you','spend on drinks?'),40)+p('A rough guess for one week is fine.')+'<div style="margin-top: 104px">'+stepper('down','up','{{ money }}','Dollars a week',72)+'</div>'+p('We use it to show how much you save.',48,17,al='center'),
 "state = { n: 35 };\nrenderVals() {\nreturn {\nmoney: '$' + this.state.n,\ndown: () => this.setState({ n: Math.max(5, this.state.n - 5) }),\nup: () => this.setState({ n: Math.min(500, this.state.n + 5) }),\n};\n}")
setup('Why','Your reason',3,'Spend','Reminder',h1(ln('Why are you','doing this?'),40)+p('We’ll show it back to you when a craving hits.')+'<label for="why" style="margin-top: 44px; font-size: 17px; line-height: 1.4; color: #56607a"><b style="font-weight: 600; color: #141b2b">Your reason</b> (be honest, it’s the best thing you can do)</label><textarea id="why" rows="5" style="color-scheme: light; background: #fffcf5; margin-top: 12px; box-sizing: border-box; width: 100%; padding: 20px 22px; border: 1.5px solid #9aa7c2; border-radius: 28px; resize: none; font: 500 21px/1.4 -apple-system, BlinkMacSystemFont, Inter, system-ui, sans-serif; letter-spacing: -0.015em; color: #141b2b">Better sleep, clearer mornings</textarea>')
def wheel(k,w,lab): return f'<div ref="{{{{ {k}Ref }}}}" onScroll="{{{{ {k}Scroll }}}}" tabindex="0" aria-label="{lab}" style="position: relative; width: {w}px; height: 216px; overflow-y: scroll; scroll-snap-type: y mandatory; box-sizing: border-box; padding: 86px 0; text-align: center"><sc-for list="{{{{ {k}List }}}}" as="x" hint-placeholder-count="5"><div style="height: 44px; line-height: 44px; scroll-snap-align: center; font-size: 27px; font-weight: 500; letter-spacing: -0.02em; font-variant-numeric: tabular-nums">{{{{ x }}}}</div></sc-for></div>'
def chip(k,t): return f'<button type="button" onClick="{{{{ {k} }}}}" aria-pressed="{{{{ {k}On }}}}" style="flex: 1 1 0; height: 46px; padding: 0; border: 0; border-radius: 999px; font-size: 17px; font-weight: 500; background: {{{{ {k}Bg }}}}; color: {{{{ {k}C }}}}">{t}</button>'
setup('Reminder','Reminders',4,'Why','FirstWeek',h1(ln('When should','we check in?'),40)+
 '<div style="position: relative; display: flex; justify-content: center; gap: 6px; margin-top: 16px; perspective: 700px; -webkit-mask-image: linear-gradient(transparent, #000 30%, #000 70%, transparent); mask-image: linear-gradient(transparent, #000 30%, #000 70%, transparent)"><div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: 86px; height: 44px; border-radius: 16px; background: #eaf1fd"></div>'+wheel('h',84,'Hour')+wheel('m',84,'Minute')+wheel('a',84,'Morning or evening')+'</div>'+
 '<div style="display: flex; gap: 10px; margin-top: 18px">'+chip('all','Every day')+chip('end','Weekends')+'</div>'+
 '<div role="group" aria-label="Days" style="display: flex; justify-content: space-between; margin-top: 16px"><sc-for list="{{ days }}" as="d" hint-placeholder-count="7"><button type="button" onClick="{{ d.flip }}" aria-pressed="{{ d.on }}" aria-label="{{ d.name }}" style="width: 44px; height: 44px; padding: 0; border: 0; border-radius: 50%; font-size: 17px; font-weight: 600; background: {{ d.bg }}; color: {{ d.c }}">{{ d.n }}</button></sc-for></div>'+
 '<p aria-live="polite" style="margin: 20px 0 0; text-align: center; font-size: 18px; font-weight: 600; letter-spacing: -0.015em">{{ sum }}</p>'+p('Miss a day? You can log the whole week at once.',5,16,al='center'),label='Turn on reminders',logic='''state = { h: 9, m: 0, a: 1, d: [1, 1, 1, 1, 1, 1, 1] };
H = Array.from({ length: 84 }, (_, i) => String(i % 12 + 1));
M = Array.from({ length: 84 }, (_, i) => String(i % 12 * 5).padStart(2, '0'));
turn = (el) => { const at = el.scrollTop / 44, k = el.querySelectorAll('div'); k.forEach((x, i) => { const g = i - at, a = Math.abs(g); if (a < 4) { x.style.transform = 'rotateX(' + (-g * 22).toFixed(1) + 'deg) scale(' + (1 - a * 0.05).toFixed(3) + ')'; x.style.color = a < 0.5 ? '#141b2b' : '#7a859d'; } }); return Math.max(0, Math.min(k.length - 1, Math.round(at))); };
start = (i) => (el) => { if (el && !el.dataset.set) { el.dataset.set = 1; el.scrollTop = i * 44; this.turn(el); } };
hRef = this.start(44); mRef = this.start(36); aRef = this.start(1);
renderVals() {
const s = this.state, N = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'], c = s.d.reduce((x, y) => x + y, 0), end = s.d.join('') === '0000011';
const on = N.filter((_, i) => s.d[i]).map((x) => x.slice(0, 3)), time = s.h + ':' + String(s.m).padStart(2, '0') + (s.a ? ' PM' : ' AM');
const look = (k, v) => ({ [k + 'On']: v, [k + 'Bg']: v ? '#0a5cff' : '#eaf1fd', [k + 'C']: v ? '#ffffff' : '#141b2b' });
return {
hRef: this.hRef, mRef: this.mRef, aRef: this.aRef, hList: this.H, mList: this.M, aList: ['AM', 'PM'],
hScroll: (e) => { const v = this.turn(e.currentTarget) % 12 + 1; if (v !== s.h) this.setState({ h: v }); },
mScroll: (e) => { const v = this.turn(e.currentTarget) % 12 * 5; if (v !== s.m) this.setState({ m: v }); },
aScroll: (e) => { const v = this.turn(e.currentTarget); if (v !== s.a) this.setState({ a: v }); },
...look('all', c === 7), ...look('end', end), all: () => this.setState({ d: [1, 1, 1, 1, 1, 1, 1] }), end: () => this.setState({ d: [0, 0, 0, 0, 0, 1, 1] }),
days: N.map((name, i) => ({ name, n: name[0], on: !!s.d[i], bg: s.d[i] ? '#0a5cff' : '#eaf1fd', c: s.d[i] ? '#ffffff' : '#141b2b', flip: () => this.setState({ d: s.d.map((x, j) => j === i ? 1 - x : x) }) })),
sum: !c ? 'No reminders' : (c === 7 ? 'Every day' : end ? 'Weekends' : c > 4 ? c + ' days a week' : on.length === 1 ? on[0] : on.slice(0, -1).join(', ') + ' and ' + on[on.length - 1]) + ' at ' + time,
};
}''',css='')
NEXT='@keyframes inA{from{opacity:0;transform:translateX(46px)}to{opacity:1;transform:none}}@keyframes inB{from{opacity:0;transform:translateX(46px)}to{opacity:1;transform:none}}\n'
LONG="['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']"
scr('FirstWeek','First week, joining on a Friday',nav(back('Reminder'))+
 If('ask',col(150,p('First, your week so far',0,19,al='center')+'<div style="animation: {{ slide }} .4s cubic-bezier(.2,.8,.3,1)">'+h1('How many drinks<span style="display: block">on {{ day }}?</span>',40,'center','margin-top: 12px')+'<div style="margin-top: 76px">'+stepper('down','up','{{ n }}','Drinks that day',88)+'</div></div><div style="display: flex; flex-direction: column; align-items: center; gap: 8px; margin-top: 64px">'+hbtn('next','{{ label }}',pad=58)+If('canBack',tbtn('prev','Previous day'),'false')+'</div>'))+
 If('done',col(150,'<div aria-hidden="true" style="font-size: 104px; line-height: 124px; text-align: center; animation: popA .55s">😊</div>'+h1('You’re all set.',42,'center','margin-top: 22px')+p('{{ note }}',14,19,al='center')+'<div style="display: flex; flex-direction: column; align-items: center; margin-top: 36px">'+btn('Today','Start today',pad=44)+'</div>'),'false')+
 strip(700),css=POP+NEXT,logic=f'''state = {{ i: 0, v: [0, 0, 0, 0, 0], done: false }};
{WEEKJS}
renderVals() {{
const s = this.state, put = (x) => this.setState({{ v: s.v.map((y, j) => j === s.i ? x : y) }});
return {{
note: s.v.reduce((a, b) => a + b, 0) > 7 ? 'That’s over your limit, so we’ll start counting from today.' : 'You have ' + (7 - s.v.reduce((a, b) => a + b, 0)) + ' drinks left this week.',
ask: !s.done, done: s.done, day: {LONG}[s.i], n: s.v[s.i], slide: s.i % 2 ? 'inA' : 'inB', label: s.i === 4 ? 'Finish' : 'Next day', canBack: s.i > 0,
down: () => put(Math.max(0, s.v[s.i] - 1)), up: () => put(Math.min(30, s.v[s.i] + 1)),
next: () => this.setState(s.i < 4 ? {{ i: s.i + 1 }} : {{ done: true }}), prev: () => this.setState({{ i: s.i - 1 }}),
week: this.week([0, 1, 2, 3, 4, 5, 6].map((j) => j < s.i || s.done && j < 5 ? 'g' : 'o'), s.done ? 4 : s.i),
}};
}}''')

# ---------- every day
DROP='@keyframes fall{0%{transform:translateY(-30px) scale(.5);opacity:0}25%{opacity:1}100%{transform:translateY(118px) scale(1);opacity:1}}\n'
DROPEL='<svg aria-hidden="true" width="26" height="34" viewBox="0 0 26 34" style="position: absolute; z-index: 6; left: 182px; top: 100px; animation: fall .42s cubic-bezier(.5,0,.9,.6) both"><path d="M13 1C19 10 25 16 25 22a12 12 0 0 1-24 0C1 16 7 10 13 1Z" fill="#1c69ff"></path><path d="M7 22a6 6 0 0 0 5 6" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".8"></path></svg>'
CR='<a href="Craving.dc.html" style="display: flex; align-items: center; height: 44px; margin-top: 8px; font-size: 17px">Having a craving?</a>'
HINT='<p style="position: absolute; left: 24px; right: 24px; top: 714px; margin: 0; text-align: center; font-size: 16px; color: #56607a">{{ hint }}</p>\n'
AT=lambda n,t:f'<div style="position: absolute; z-index: 3; left: {(390-n)//2}px; top: {t}px">{orb(n)}</div>\n'
def act(x,top=24,cr=True): return f'<div style="display: flex; flex-direction: column; align-items: center; margin-top: {top}px">{x}{CR if cr else ""}</div>'
# under the weekly limit, any day adds a drop, with or without a drink
def today(name,title,st,view,live=False):
    on=lambda v:str(view==v).lower()
    scr(name,title,nav(LOGO,lnk('Help','Get help'))+AT(196,106)+
     If('ask',col(322,h1(ln('How many','drinks today?'),38,'center')+'<div style="margin-top: 18px">'+stepper('down','up','{{ n }}','Drinks today',68)+'</div>'+act(hbtn('save','Save',pad=60),22),'center'),on('ask'))+
     If('good',col(352,h1('{{ fill }} good days.',42,'center')+p('{{ sub }}',10,19,al='center')+act(hbtn('again','Change answer',QUIET),26),'center'),on('good'))+
     If('over',col(352,h1('Thanks for being honest.',30,'center','white-space: nowrap')+p('You keep everything you’ve earned.',10,18,al='center')+act(hbtn('again','Change answer',QUIET),26),'center'),on('over'))+
     strip(636)+HINT+tabs(0),
     logic=cls(st,f"""const total = 3 + s.n, left = 7 - total;
return {{
{ORBV}
fill: s.fill, ask: s.view === 'ask', good: s.view === 'good', over: s.view === 'over', n: s.n,
down: () => this.setState({{ n: Math.max(0, s.n - 1) }}), up: () => this.setState({{ n: Math.min(30, s.n + 1) }}),
save: () => {{ const ok = left >= 0; this.setState({{ view: ok ? 'good' : 'over', fill: ok ? 5 : 4 }}); if (ok) this.pour(5); }}, again: () => {{ this.setState({{ view: 'ask', fill: 4 }}); this.pour(4); }},
sub: left === 0 ? 'You’re right at your limit.' : 'You’re under your limit.',
hint: s.view === 'ask' ? '3 of 7 drinks this week' : s.view === 'good' ? total + ' of 7 drinks this week' : -left + ' over your limit. A fresh orb starts Monday.',
week: this.week(['g', 'g', 'g', 'g', s.view === 'good' ? 'g' : s.view === 'over' ? 'd' : 'o', 'o', 'o'], 4),
}};""",WEEKJS,live))
today('Today','Today',"{ view: 'ask', fill: 4, n: 0 }",'ask',True)
today('TodayGood','After 2 drinks, still under the limit',"{ view: 'good', fill: 5, n: 2 }",'good')
today('TodaySlip','Over the limit',"{ view: 'over', fill: 4, n: 5 }",'over')
scr('TodayQuit','Today, when quitting',nav(LOGO,lnk('Help','Get help'))+AT(216,110)+
 If('ask',col(362,h1(ln('Did you stay','alcohol-free today?'),36,'center')+act('<div style="display: flex; gap: 14px">'+hbtn('yes','Yes, I did',pad=30)+hbtn('no','I had a drink',QUIET)+'</div>'),'center'))+
 If('good',col(362,h1('5 good days.',42,'center')+p('Your orb is filling up.',10,19,al='center')+act(hbtn('again','Change answer',QUIET)),'center'),'false')+
 If('over',col(362,h1('Thanks for being honest.',30,'center','white-space: nowrap')+p('You keep everything you’ve earned.',10,18,al='center')+act(hbtn('again','Change answer',QUIET)),'center'),'false')+
 strip(636)+HINT+tabs(0),
 logic=cls("{ view: 'ask', fill: 4 }",f"""return {{
{ORBV}
ask: s.view === 'ask', good: s.view === 'good', over: s.view === 'over',
yes: () => {{ this.setState({{ view: 'good', fill: 5 }}); this.pour(5); }}, no: () => this.setState({{ view: 'over' }}), again: () => {{ this.setState({{ view: 'ask', fill: 4 }}); this.pour(4); }},
hint: s.view === 'ask' ? '3 good days to a full orb' : s.view === 'good' ? '2 good days to a full orb' : 'A fresh orb starts Monday',
week: this.week(['g', 'g', 'g', 'g', s.view === 'good' ? 'g' : s.view === 'over' ? 'd' : 'o', 'o', 'o'], 4),
}};""",WEEKJS))
scr('CatchUp','Logging a whole week on Friday',nav(back('Today'),'<span style="font-size: 15px; color: #56607a">{{ count }}</span>')+AT(176,104)+
 If('ask',col(306,'<div style="animation: {{ slide }} .4s cubic-bezier(.2,.8,.3,1)">'+h1('How many drinks<span style="display: block">on {{ day }}?</span>',38,'center')+'</div><div style="margin-top: 22px">'+stepper('down','up','{{ n }}','Drinks that day',72)+'</div><div style="display: flex; flex-direction: column; align-items: center; margin-top: 26px">'+hbtn('next','{{ label }}',pad=58)+'<div style="height: 52px; padding-top: 6px">'+If('canBack',tbtn('prev','Previous day'),'false')+'</div></div>'))+
 If('done',col(352,h1('All caught up.',42,'center')+p('{{ result }}',12,19,al='center')+'<div style="display: flex; flex-direction: column; align-items: center; margin-top: 28px">'+If('fine',btn('TodayGood','Done',pad=56),'false')+If('over',btn('TodaySlip','Done',pad=56),'false')+tbtn('restart','Start over')+'</div>'),'false')+strip(660)+'<p style="position: absolute; left: 24px; right: 24px; top: 742px; margin: 0; text-align: center; font-size: 16px; color: #56607a">{{ sum }} of 7 drinks this week</p>\n',css=NEXT,
 logic=cls("{ i: 0, fill: 0, v: [0, 0, 0, 0, 0], done: false }",f"""const ok = (v, k) => v.slice(0, k + 1).reduce((a, b) => a + b, 0) <= 7, good = (k) => [0, 1, 2, 3, 4].filter((j) => j < k && ok(s.v, j)).length;
const to = (i, done) => {{ const fill = good(done ? 5 : i); this.setState({{ i, done, fill }}); if (fill !== s.fill) this.pour(fill); }};
const put = (x) => this.setState({{ v: s.v.map((y, j) => j === s.i ? x : y) }});
return {{
{ORBV}
fine: s.fill === 5, over: s.fill < 5, ask: !s.done, done: s.done, day: {LONG}[s.i], n: s.v[s.i], slide: s.i % 2 ? 'inA' : 'inB', count: s.done ? '' : 'Day ' + (s.i + 1) + ' of 5', canBack: s.i > 0, label: s.i === 4 ? 'Finish' : 'Next day',
down: () => put(Math.max(0, s.v[s.i] - 1)), up: () => put(Math.min(30, s.v[s.i] + 1)), next: () => s.i < 4 ? to(s.i + 1, false) : to(4, true), prev: () => to(s.i - 1, false),
restart: () => {{ this.setState({{ i: 0, v: [0, 0, 0, 0, 0], fill: 0, done: false }}); this.pour(0); }},
result: s.fill === 5 ? '5 good days. Two to go.' : 'Thanks for being honest.', sum: s.v.reduce((a, b, j) => a + (s.done || j <= s.i ? b : 0), 0),
week: this.week([0, 1, 2, 3, 4, 5, 6].map((j) => j < s.i || s.done && j < 5 ? (ok(s.v, j) ? 'g' : 'd') : 'o'), s.i),
}};""",WEEKJS))

# the big moment
# digits that roll into place
ROLL="""cols(from, to, open, dur) {
const b = to.toLocaleString('en-US'), a = from.toLocaleString('en-US').padStart(b.length, ' ');
return b.split('').map((ch, i) => {
const x = a[i], list = [];
if (ch === ',') list.push(x === ',' ? ',' : ' ', ',');
else if (x === ' ') list.push(' ', ch);
else { let v = +x; list.push(v); while (v !== +ch) { v = (v + 1) % 10; list.push(v); } if (from === 0 && i) for (let k = 1; k <= 10; k++) list.push((+ch + k) % 10); }
return { list, y: 'translateY(' + (open ? -(list.length - 1) * 1.6 : 0).toFixed(2) + 'em)', tr: open ? 'transform ' + (dur + i * 0.09).toFixed(2) + 's cubic-bezier(.16,.84,.24,1)' : 'none' };
});
}"""
def roll(sz): return f'<span aria-hidden="true" style="display: flex; justify-content: center; box-sizing: content-box; padding: 0 .2em; height: 1.6em; font-size: {sz}; line-height: 1.6; font-weight: 600; letter-spacing: -0.055em; font-variant-numeric: tabular-nums; overflow: hidden; -webkit-mask-image: linear-gradient(transparent 9%, #000 21%, #000 84%, transparent 93%); mask-image: linear-gradient(transparent 9%, #000 21%, #000 84%, transparent 93%)"><sc-for list="{{{{ cols }}}}" as="c" hint-placeholder-count="3"><span style="display: flex; flex-direction: column; align-items: center; transform: {{{{ c.y }}}}; transition: {{{{ c.tr }}}}"><sc-for list="{{{{ c.list }}}}" as="x" hint-placeholder-count="1"><span style="flex: none; height: 1.6em; white-space: pre">{{{{ x }}}}</span></sc-for></span></sc-for></span>'
MOMENT="""touched = () => { if (this.state.view === 'done' && !this.busy) this.go(); };
go = () => {
if (this.busy) return;
const o = this.o;
if (!o || matchMedia('(prefers-reduced-motion: reduce)').matches) { this.setState({ view: 'done', num: true }); return; }
this.busy = true; o.light(); this.setState({ view: 'go', num: false });
const t0 = performance.now(), ease = (x) => { x = Math.max(0, Math.min(1, x)); return x * x * x * (x * (6 * x - 15) + 10); };
let lit = false, shown = false, told = false;
o.wake(); o.tick = (now) => {
const t = (now - t0) / 1000;
const c = Math.max(0, Math.min(1, (t - 0.72) / 1.08)), pull = 0.16 * c + 0.84 * c * c * c * c;
o.dr = t < 1.8 ? ease(t / 0.5) * (1 - pull) : 0;
o.dy = 0.55 * ease(t / 0.7) + 0.25 * Math.min(t, 1.8) + 1.1 * c * c * c;
o.k = 1 - 0.04 * ease(t / 0.5) * (1 - c * c * c) + (t > 1.72 ? 0.04 * Math.sin(Math.min(1, (t - 1.72) / 0.6) * Math.PI) : 0);
if (t > 1.68 && !lit) { lit = true; o.hit(1.5); }
if (t > 1.7 && !shown) { shown = true; this.setState({ num: true }); }
if (t > 1.85 && !told) { told = true; this.setState({ view: 'done' }); }
if (t > 2.5) { o.tick = null; o.dr = 0; o.dy = 0; o.k = 1; this.busy = false; }
};
};"""
def moment(name,title,frm,give,view,nxt,label,live=False,sub='You stayed under your limit.'):
    num=f'<span role="img" aria-label="{frm+give:,} liters in total" style="position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; color: #ffffff; pointer-events: none; opacity: {{{{ numOp }}}}; filter: {{{{ numBlur }}}}; transform: {{{{ numSc }}}}; transition: {{{{ numTr }}}}">{roll("64px" if frm+give>999 else "82px")}<span style="position: relative; margin-top: {-7 if frm+give>999 else -17}px; font-size: 17px; font-weight: 500; opacity: .92">liters in total</span></span>'
    layer=lambda k,x:f'<div style="position: absolute; z-index: 2; left: 24px; right: 24px; top: 470px; display: flex; flex-direction: column; align-items: center; opacity: {{{{ {k}Op }}}}; visibility: {{{{ {k}Vis }}}}; transform: {{{{ {k}Y }}}}; transition: opacity .4s ease, visibility .4s, transform .7s cubic-bezier(.2,.8,.2,1)">{x}</div>\n'
    scr(name,title,'<div aria-hidden="true" style="position: absolute; left: -35px; top: 34px; width: 460px; height: 460px; border-radius: 50%; background: radial-gradient(closest-side, rgba(64,146,255,.30), rgba(120,184,255,.12) 62%, rgba(150,200,255,0)); opacity: {{ glow }}; transition: opacity .9s ease"></div>\n'+
     f'<div style="position: absolute; z-index: 3; left: 65px; top: 134px">{orb(260,num)}</div>\n'+
     layer('full',h1('You did it.',50,'center')+p(sub,12,20,al='center')+'<div style="margin-top: 40px">'+hbtn('go','Donate now',pad=52)+'</div>')+
     layer('done',h1(ln(f'You gave {give} liters','this week.'),40,'center')+p('We send it to charity: water on February 1.',16,17,al='center')+f'<div style="display: flex; flex-direction: column; align-items: center; gap: 6px; margin-top: 34px">'+btn(nxt,label,pad=54)+under('See my orb','MyOrb')+'</div>'),
     logic=cls(f"{{ view: '{view}', fill: 7, num: {'false' if view=='full' else 'true'} }}",f"""const on = (k, v) => ({{ [k + 'Op']: v ? 1 : 0, [k + 'Vis']: v ? 'visible' : 'hidden', [k + 'Y']: v ? 'none' : 'translateY(10px)' }});
return {{
{ORBV}
go: this.go, ...on('full', s.view === 'full'), ...on('done', s.view === 'done'), glow: s.num ? 1 : 0,
numOp: s.num ? 1 : 0, numBlur: s.num ? 'blur(0px) drop-shadow(0 2px 10px rgba(0,36,150,.42))' : 'blur(18px) drop-shadow(0 2px 10px rgba(0,36,150,0))', numSc: s.num ? 'scale(1)' : 'scale(1.14)',
numTr: s.num ? 'opacity .55s ease, filter .75s cubic-bezier(.2,.7,.2,1), transform .85s cubic-bezier(.2,.8,.2,1)' : 'opacity .2s, filter .2s, transform 0s .2s',
cols: this.cols(this.FROM, this.FROM + this.GIVE, s.num, 0.75),
}};""",f'DEEP = true;\nFROM = {frm};\nGIVE = {give};\n'+ROLL+'\n'+MOMENT,live))
moment('GoodWeek','A good week: tap Donate now',165,55,'full','Paywall','Continue',True)
moment('Donate','Donated (tap the orb to replay)',165,55,'done','Paywall','Continue')

# ---------- progress
def stats(a,b,c): return f'<div style="border-top: {LINE}">'+row('Money saved',a,big=True)+row('Good days',b,big=True)+row('Water being donated',c,'Water',True,big=True)+'</div>'
def dots(st): return '<div style="display: flex; gap: 7px; margin-top: 18px">'+''.join(f'<span style="display: grid; place-items: center; width: 24px; height: 24px; box-sizing: border-box; border-radius: 50%; {"background: #0a5cff" if x=="g" else "background: #cfdcf2" if x=="d" else "border: 1.5px solid #b9c5dc"}">{(TK%"#fff").replace("17","13") if x=="g" else ""}</span>' for x in st)+'</div>'
def wk(t,d,st,cap):
    n=st.count('g'); return f'<a href="{"Today" if t=="This week" or t=="Your first week" else "Week"}.dc.html" style="flex: none; scroll-snap-align: center; box-sizing: border-box; width: 270px; height: 332px; padding: 24px 0 0; border-radius: 36px; direction: ltr; display: flex; flex-direction: column; align-items: center; color: #141b2b; background: #f2f7ff">{oimg(n,146)}<span style="margin-top: 14px; font-size: 21px; font-weight: 600; letter-spacing: -0.03em">{t}</span><span style="margin-top: 2px; font-size: 15px; color: #56607a">{d}</span>{dots(st)}<span style="margin-top: 14px; font-size: 15px; color: #56607a">{cap}</span></a>'
def progress(name,title,head,cards,a,b,c,link=True):
    scr(name,title,nav(f'<h1 style="margin: 0; font-size: 34px; font-weight: 600; letter-spacing: -0.045em">{head}</h1>',lnk('AllWeeks','See all','#0a4fe0') if link else '')+
     f'<div role="region" tabindex="0" aria-label="Weeks, newest first" style="position: absolute; z-index: 2; left: 0; right: 0; top: 124px; display: flex; gap: 12px; direction: rtl; overflow-x: auto; scroll-snap-type: x mandatory; box-sizing: border-box; padding: 0 60px">{"".join(cards)}</div>\n'+
     (f'<p style="position: absolute; left: 24px; right: 24px; top: 470px; margin: 0; text-align: center; font-size: 15px; color: #56607a">Swipe for past weeks</p>\n' if link else '')+col(520 if link else 500,stats(a,b,c))+tabs(1))
G='ggggggg'
progress('Progress','Progress in week 5','Your weeks',[wk('This week','Jan 11 – 17','gggggoo','5 good days'),wk('Week 4','Jan 4 – 10',G,'Full orb'),wk('Week 3','Dec 28 – Jan 3',G,'Full orb'),wk('Week 2','Dec 21 – 27',G,'Full orb'),wk('Week 1','Dec 14 – 20',G,'Full orb')],'$165','33','220 liters')
scr('AllWeeks','Every week, after 100 weeks',nav(back('Progress'))+'<div style="position: absolute; z-index: 2; left: 0; right: 0; top: 104px; bottom: 0; overflow-y: auto; box-sizing: border-box; padding: 4px 24px 116px">'+h1('100 weeks',42)+p('{{ good }} full orbs',8,18)+
 '<sc-for list="{{ months }}" as="m" hint-placeholder-count="3"><h2 style="margin: 34px 0 14px; font-size: 19px; font-weight: 600; letter-spacing: -0.025em">{{ m.name }}</h2><div style="display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 14px 8px"><sc-for list="{{ m.weeks }}" as="w" hint-placeholder-count="4"><a href="Week.dc.html" aria-label="{{ w.label }}" style="display: flex; flex-direction: column; align-items: center; gap: 6px; font-size: 14px; color: #56607a"><span style="position: relative; display: block; width: 58px; height: 58px"><img src="{{ w.src }}" alt="" loading="lazy" style="position: absolute; left: -11.6px; top: -11.6px; display: block; width: 81.2px; height: 81.2px"></span>{{ w.n }}</a></sc-for></div></sc-for></div>\n'+tabs(1),
 logic='''ORBS = '''+json.dumps(ORB)+''';
renderVals() {
const months = []; let good = 0;
for (let n = 100; n > 0; n--) {
const r = (n * 7919 + 13) % 97 / 97, f = n < 6 || n === 100 ? 7 : n === 37 ? 5 : r < 0.8 ? 7 : r < 0.88 ? 6 : r < 0.95 ? 5 : 3; if (f === 7) good++;
const name = new Date(Date.UTC(2026, 11, 14 + (n - 1) * 7)).toLocaleDateString('en-US', { month: 'long', year: 'numeric', timeZone: 'UTC' });
if (!months.length || months[months.length - 1].name !== name) months.push({ name, weeks: [] });
months[months.length - 1].weeks.push({ n, src: this.ORBS[f], label: 'Week ' + n + ', ' + f + ' of 7 good days' });
}
return { months, good };
}''')
progress('ProgressEmpty','Progress on day one','Your weeks',[wk('Your first week','Dec 14 – 20','ooooooo','Starts today')],'$0','0','0 liters',False)
MB='display: grid; place-items: center; width: 40px; height: 40px; padding: 0 0 2px; border: 0; border-radius: 50%; font-size: 21px; line-height: 1; background: #e6efff'
scr('Week','One week up close (tap a day)',nav(back('AllWeeks'))+f'<div style="position: absolute; z-index: 3; left: 135px; top: 84px">{orb(120)}</div>\n'+col(226,h1('Week 37',36,'center')+p('Aug 23 – 29. {{ sum }} drinks, limit 7.',6,16,al='center')+
 f'<div style="margin-top: 16px"><sc-for list="{{{{ days }}}}" as="d" hint-placeholder-count="7"><div style="display: flex; align-items: center; justify-content: space-between; height: 58px; border-bottom: {LINE}; font-size: 17px"><button type="button" onClick="{{{{ d.pick }}}}" aria-expanded="{{{{ d.on }}}}" style="flex: 1; display: flex; align-items: center; justify-content: space-between; height: 58px; padding: 0; border: 0; background: none; color: #141b2b"><span style="display: flex; align-items: center; gap: 14px"><span style="width: 16px; height: 16px; border-radius: 50%; background: {{{{ d.bg }}}}; transition: background .3s"></span>{{{{ d.n }}}}</span><span style="color: #56607a">{{{{ d.t }}}}</span></button><sc-if value="{{{{ d.on }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="display: flex; align-items: center; gap: 6px"><button type="button" onClick="{{{{ d.down }}}}" aria-label="Fewer drinks" style="{MB}">−</button><span aria-live="polite" style="width: 30px; text-align: center; font-size: 21px; font-weight: 600">{{{{ d.c }}}}</span><button type="button" onClick="{{{{ d.up }}}}" aria-label="More drinks" style="{MB}">+</button></span></sc-if></div></sc-for></div>')+tabs(1),
 logic=cls("{ fill: 5, d: [0, 1, 0, 2, 3, 3, 0], sel: -1 }",f"""const run = (d) => {{ let t = 0; return d.map((x) => (t += x) <= 7); }}, ok = run(s.d);
const put = (i, x) => {{ const d = s.d.map((y, j) => j === i ? Math.max(0, Math.min(30, x)) : y), fill = run(d).filter(Boolean).length; this.setState({{ d, fill }}); if (fill !== s.fill) this.pour(fill); }};
return {{
{ORBV}
sum: s.d.reduce((a, b) => a + b, 0),
days: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'].map((n, i) => ({{ n, c: s.d[i], on: s.sel === i, bg: ok[i] ? '#0a5cff' : '#cfdcf2', t: s.sel === i ? '' : s.d[i] === 0 ? 'No drinks' : s.d[i] === 1 ? '1 drink' : s.d[i] + ' drinks', pick: () => this.setState({{ sel: s.sel === i ? -1 : i }}), down: () => put(i, s.d[i] - 1), up: () => put(i, s.d[i] + 1) }})),
}};"""))
W='border-top: 1px solid rgba(255,255,255,.28); '
def wr(l,r): return f'<div style="{W}display: flex; align-items: center; justify-content: space-between; min-height: 64px; font-size: 18px"><span>{l}</span><span style="font-size: 23px; font-weight: 600; letter-spacing: -0.03em">{r}</span></div>'
scr('Water','The water we share',f'<img src="{D}" alt="" style="position: absolute; left: 0; top: 0; width: 390px; height: 844px">\n'+nav(back('Progress','#ffffff'))+col(150,p('Together, we’re donating',0,20,'#ffffff','center')+'<button type="button" onClick="{{ again }}" aria-label="41,745" style="display: block; width: 100%; margin: -15px 0 -20px; padding: 0; border: 0; background: none; color: #ffffff">'+roll('84px')+'</button>'+p('liters of clean water.',12,20,'#ffffff','center')+'<div style="margin-top: 96px">'+wr('From you','220 liters')+wr('Next donation','February 1')+
 f'<details style="{W}"><summary style="display: flex; align-items: center; justify-content: space-between; min-height: 60px; font-size: 18px"><span>How we do it</span><svg aria-hidden="true" width="15" height="15" viewBox="0 0 15 15" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><path d="M7.5 1.5v12M1.5 7.5h12"></path></svg></summary><p style="margin: 0 0 12px; font-size: 15px; line-height: 1.5">For each good week, Instead gives charity: water 5 cents on Free, 37.5 cents on Plus and 87.5 cents on Impact. By their average, $1 is about 1,100 liters. Free weeks share a $50 limit this round. We aren’t affiliated with them.</p></details></div>',extra='color: #ffffff'),bg='#0a4fe0',sb='#ffffff',logic='''state = { open: false };
'''+ROLL+'''
componentDidMount() { this.tm = setTimeout(() => this.setState({ open: true }), 260); }
componentWillUnmount() { clearTimeout(this.tm); }
again = () => { clearTimeout(this.tm); this.setState({ open: false }); this.tm = setTimeout(() => this.setState({ open: true }), 60); };
renderVals() {
return { again: this.again, cols: this.cols(0, 41745, this.state.open, matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 1) };
}''')

# ---------- you
def tile(h,k,t,d): return f'<a href="{h}.dc.html" style="flex: 1 1 0; box-sizing: border-box; height: 98px; padding: 15px 15px 0; border-radius: 22px; background: #f1f4f9; color: #141b2b">{ic(k)}<span style="display: block; margin-top: 9px; font-size: 15px; font-weight: 600">{t}</span><span style="display: block; font-size: 13px; color: #56607a">{d}</span></a>'
def item(h,k,t,r='',last=False,c='#141b2b'): return f'<a href="{h}.dc.html" style="display: flex; align-items: center; gap: 16px; height: 54px; font-size: 17px; color: {c}">{ic(k,23)}<span style="flex: 1; display: flex; align-items: center; justify-content: space-between; align-self: stretch; {"" if last else "border-bottom: "+LINE}">{t}<span style="font-size: 16px; color: #56607a">{r}</span></span></a>'
def you(extra=''):
    return col(66,'<div style="display: flex; align-items: center; justify-content: space-between"><div><h1 style="margin: 0; font-size: 34px; line-height: 1.1; font-weight: 600; letter-spacing: -0.045em">Alex</h1><p style="margin: 4px 0 0; font-size: 16px; color: #56607a">Week 5 on Plus</p></div><span aria-hidden="true" style="display: grid; place-items: center; width: 60px; height: 60px; border-radius: 50%; background: #dfeafd; color: #0a4fe0; font-size: 25px; font-weight: 600">A</span></div>'+
     '<div style="display: flex; gap: 10px; margin-top: 20px">'+tile('CutBack','goal','Goal','7 a week')+tile('Reminder','bell','Reminders','9:00 PM')+tile('Help','help','Help','24/7')+'</div>'+
     f'<a href="MyOrb.dc.html" style="display: flex; align-items: center; gap: 18px; box-sizing: border-box; height: 116px; margin-top: 10px; padding: 0 20px 0 16px; border-radius: 26px; background: #eaf2ff; color: #141b2b">{oimg(7,86)}<span style="flex: 1"><span style="display: block; font-size: 21px; font-weight: 600; letter-spacing: -0.03em">My Orb</span><span style="display: block; margin-top: 2px; font-size: 16px; color: #56607a">220 liters given</span></span>{GO.replace("8a97b3","0a4fe0")}</a>')+\
     '<div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: 398px; height: 8px; background: #f1f4f9"></div>\n'+col(414,item('Plans','plan','Plan','Plus')+item('Why','heart','My reason')+item('Spend','money','Weekly spending','$35')+item('Privacy','lock','Privacy')+item('Main','out','Sign out')+item('DeleteAccount','bin','Delete account','',True))+tabs(2)+extra
scr('You','You',you())
num=lambda n,sz:f'<span style="position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; color: #ffffff; pointer-events: none"><span style="font-size: {sz}px; line-height: 1; font-weight: 600; letter-spacing: -0.055em; text-shadow: 0 2px 14px rgba(0,30,130,.45)">{n}</span><span style="margin-top: 4px; font-size: 20px; font-weight: 500; text-shadow: 0 1px 8px rgba(0,30,130,.5)">liters</span></span>'
scr('MyOrb','My Orb (touch it)',nav(back('You'),'<span style="width: 44px"></span>')+'<h1 style="position: absolute; z-index: 3; left: 0; right: 0; top: 69px; margin: 0; text-align: center; font-size: 18px; font-weight: 600; letter-spacing: -0.02em">My Orb</h1>\n'+f'<div style="position: absolute; z-index: 3; left: 45px; top: 134px">{orb(300,num(220,96))}</div>\n'+
 '<p style="position: absolute; left: 24px; right: 24px; top: 494px; margin: 0; text-align: center; font-size: 16px; color: #56607a; opacity: {{ tip }}; transition: opacity .5s">Give it a push</p>\n'+
 col(540,f'<div style="border-top: {LINE}">'+row('Full orbs','4',big=True,H=62)+row('Water for one person','110 days',big=True,H=62)+row('Next donation','February 1','Water',True,big=True,H=62)+'</div>'),
 logic=cls('{ fill: 7, tip: 1 }',f"return {{\n{ORBV.replace(chr(39)+'Orb, '+chr(39)+' + s.fill + '+chr(39)+' of 7 days full'+chr(39),chr(39)+'Your orb, full of water'+chr(39))}\ntip: s.tip,\n}};",'DEEP = true;\ntouched = () => { if (this.state.tip) this.setState({ tip: 0 }); };',True))
CATCH={'Plus':'For half the price of your typical drink','Impact':'For the price of one drink'}
def plan(n,pr,items,hot=False,catch=''):
    li=''.join(f'<li style="display: flex; align-items: center; gap: 10px">{TK%"#0a5cff"}{i}</li>' for i in items)
    tag='<span style="padding: 5px 12px; border-radius: 99px; background: #e8f1ff; font-size: 14px; font-weight: 500; color: #0a4fe0">Your plan</span>' if hot else ''
    return f'<section style="padding: 22px 22px 24px; border-radius: 28px; background: #ffffff; box-shadow: inset 0 0 0 {"2.5px #0a5cff" if hot else "1.5px #c3cde0"}"><div style="display: flex; align-items: center; justify-content: space-between"><h2 style="margin: 0; font-size: 22px; font-weight: 600; letter-spacing: -0.03em">{n}</h2>{tag}</div><p style="margin: 6px 0 0; font-size: 17px; color: #56607a"><b style="font-size: 30px; font-weight: 600; letter-spacing: -0.04em; color: #141b2b">{pr}</b>{" a month" if pr!="$0" else ""}</p>'+(f'<p style="margin: 2px 0 0; font-size: 16px; color: #56607a">{catch}</p>' if catch else '')+f'<ul style="margin: 14px 0 0; padding: 0; list-style: none; display: grid; gap: 9px; font-size: 16px">{li}</ul></section>'
scr('Plans','Plans',nav(back('You'))+'<div style="position: absolute; z-index: 2; left: 0; right: 0; top: 104px; bottom: 0; overflow-y: auto; box-sizing: border-box; padding: 6px 24px 36px">'+h1('Tracking is free.',40)+'<div style="display: flex; flex-direction: column; gap: 14px; margin-top: 26px">'+
 plan('Free','$0',['Daily check-ins and reminders','Craving timer','55 liters a week, for 4 weeks'])+plan('Plus','$3',['Up to 412 liters a week','Weekly takeaways','A deeper look at your progress'],True,CATCH['Plus'])+plan('Impact','$7',['Up to 962 liters a week','Everything in Plus','Donation reports','Goals with friends'],False,CATCH['Impact'])+'</div></div>\n')
def pv(t,xs): return f'<section style="margin-top: 38px"><h2 style="margin: 0; font-size: 21px; font-weight: 600; letter-spacing: -0.025em">{t}</h2><ul style="margin: 12px 0 0; padding: 0; list-style: none">'+''.join(f'<li style="padding: 15px 0; border-top: {LINE}; font-size: 17px; line-height: 1.4; color: #3d4760">{x}</li>' for x in xs)+'</ul></section>'
scr('Privacy','Privacy',nav(back('You'))+col(116,h1(ln('Your answers','are yours.'),40)+pv('What we save',['Your email, so you can sign in','Your check-ins, so you don’t lose them','Your good weeks, to count the water'])+pv('What we never do',['Sell your data','Show you ads','Tell anyone how you’re doing']))+foot(under('Read the full policy','You'),30))
scr('DeleteAccount','Delete account (hold the button)',you('<div style="position: absolute; z-index: 6; inset: 0; background: rgba(8,24,72,.38)"></div>\n<div role="dialog" aria-modal="true" aria-labelledby="dl" style="position: absolute; z-index: 7; left: 10px; right: 10px; bottom: 10px; box-sizing: border-box; padding: 34px 24px 20px; border-radius: 42px; background: #ffffff">'+
 If('ask','<h2 id="dl" style="margin: 0; font-size: 32px; line-height: 1.1; font-weight: 600; letter-spacing: -0.045em">Delete everything?</h2>'+p('Your account, goal, check-ins and orbs will be gone for good.',12,17)+
 '<button type="button" onPointerDown="{{ press }}" onPointerUp="{{ lift }}" onPointerLeave="{{ lift }}" onPointerCancel="{{ lift }}" onBlur="{{ lift }}" onKeyDown="{{ key }}" onKeyUp="{{ lift }}" onContextMenu="{{ stop }}" aria-label="Hold to delete my account" style="position: relative; overflow: hidden; display: block; width: 100%; height: 60px; margin-top: 28px; padding: 0; border: 0; border-radius: 999px; background: #fbe9ec; color: #8a2338; font-size: 18px; font-weight: 500; touch-action: none; user-select: none; -webkit-user-select: none; -webkit-touch-callout: none"><span aria-hidden="true" ref="{{ fillRef }}" style="position: absolute; left: 0; top: 0; bottom: 0; width: 0%; background: #f3b9c3"></span><span style="position: relative">{{ word }}</span></button><div style="height: 6px"></div>'+under('Keep my account','You','#141b2b'))+
 If('gone','<h2 style="margin: 0; font-size: 32px; line-height: 1.1; font-weight: 600; letter-spacing: -0.045em">All gone.</h2>'+p('Take care of yourself. You’re always welcome back.',12,17)+'<div style="height: 28px"></div>'+btn('Main','Done',QUIET)+'<div style="height: 12px"></div>','false')+'</div>\n'),
 logic='''state = { gone: false, held: false };
p = 0; dir = 0; raf = 0; last = 0;
fillRef = (el) => { this.bar = el; };
componentWillUnmount() { cancelAnimationFrame(this.raf); }
run = (now) => {
const dt = Math.min(0.05, (now - this.last) / 1000 || 0.016); this.last = now;
this.p = Math.max(0, Math.min(1, this.p + (this.dir > 0 ? dt / 1.8 : -dt / 0.7)));
if (this.bar) this.bar.style.width = (this.p * 100).toFixed(1) + '%';
if (this.p >= 1) { this.raf = 0; this.setState({ gone: true }); return; }
this.raf = this.dir > 0 || this.p > 0 ? requestAnimationFrame(this.run) : 0;
};
hold(d) { this.dir = d; this.setState({ held: d > 0 }); if (!this.raf) { this.last = performance.now(); this.raf = requestAnimationFrame(this.run); } }
renderVals() {
const s = this.state;
return {
ask: !s.gone, gone: s.gone, word: s.held ? 'Keep holding' : 'Hold to delete', fillRef: this.fillRef,
press: () => this.hold(1), lift: () => { if (this.dir > 0) this.hold(-1); }, key: (e) => { if ((e.key === ' ' || e.key === 'Enter') && !e.repeat) { e.preventDefault(); this.hold(1); } }, stop: (e) => e.preventDefault(),
};
}''')

# ---------- after four weeks
def choose(k,n,pr,l): return f'<button type="button" onClick="{{{{ {k} }}}}" aria-pressed="{{{{ {k}On }}}}" style="display: block; width: 100%; box-sizing: border-box; padding: 20px 22px; border: 0; border-radius: 30px; text-align: left; color: #141b2b; background: {{{{ {k}Bg }}}}; box-shadow: {{{{ {k}Ring }}}}"><span style="display: flex; align-items: baseline; justify-content: space-between"><span style="font-size: 23px; font-weight: 600; letter-spacing: -0.035em">{n}</span><span style="font-size: 16px; color: #56607a"><b style="font-size: 27px; font-weight: 600; letter-spacing: -0.04em; color: #141b2b">{pr}</b> a month</span></span><span style="display: block; margin-top: 6px; font-size: 17px; color: #56607a">{CATCH[n]}</span><span style="display: block; margin-top: 12px; font-size: 17px; font-weight: 600; letter-spacing: -0.015em; color: #0a4fe0">Up to {l} liters a week</span></button>'
scr('Paywall','After four weeks',f'<div style="position: absolute; left: 141px; top: 62px">{oimg(7,108)}</div>\n'+col(184,h1(ln('Keep your','orb filling.'),42,'center')+p('Your four free weeks gave 220 liters.',12,18,al='center')+'<div style="display: flex; flex-direction: column; gap: 12px; margin-top: 26px">'+choose('plus','Plus','$3','412')+choose('impact','Impact','$7','962')+'</div>')+
 '<div style="position: absolute; z-index: 3; left: 24px; right: 24px; bottom: 20px; display: flex; flex-direction: column">'+btn('You','{{ label }}')+p('{{ terms }}',10,14,al='center')+under('Keep tracking for free','Today')+'<div style="display: flex; justify-content: center; gap: 22px"><a href="Paywall.dc.html" style="padding: 6px 0; font-size: 13px; color: #56607a">Restore purchase</a><a href="Privacy.dc.html" style="padding: 6px 0; font-size: 13px; color: #56607a">Terms</a><a href="Privacy.dc.html" style="padding: 6px 0; font-size: 13px; color: #56607a">Privacy</a></div></div>\n',
 logic='''state = { pick: 'plus' };
renderVals() {
const s = this.state.pick, one = (k) => ({ [k]: () => this.setState({ pick: k }), [k + 'On']: s === k, [k + 'Ring']: s === k ? 'inset 0 0 0 2.5px #0a5cff' : 'inset 0 0 0 1.5px #c3cde0', [k + 'Bg']: s === k ? '#f4f8ff' : '#ffffff' });
return { ...one('plus'), ...one('impact'), label: s === 'plus' ? 'Continue with Plus' : 'Continue with Impact', terms: (s === 'plus' ? '$3' : '$7') + ' a month. Cancel anytime.' };
}''')
moment('DonatePlus','A good week on Plus',220,412,'full','Today','Continue')
moment('DonateImpact','A good week on Impact',220,962,'full','Today','Continue')

rows=[('Getting started',['Main','HowItWorks','SignIn','Goal','CutBack','Spend','Why','Reminder','FirstWeek']),('Every day',['LockScreen','Today','TodayGood','TodaySlip','CatchUp','TodayQuit','GoodWeek','Donate']),('Cravings and help',['Craving','CravingDone','Help']),('Progress',['Progress','AllWeeks','Week','ProgressEmpty','Water']),('You',['You','MyOrb','Plans','Privacy','DeleteAccount']),('After four weeks',['Paywall','DonatePlus','DonateImpact'])]
c=json.load(open(R+'canvas.json')); c['boards']={};c['order']=[];c['notes']={};k=0
for r,(t,ns) in enumerate(rows):
    y=r*1240; c['notes'][f't{r+1}']={'x':0,'y':y-240,'text':t,'kind':'title1','maxW':len(ns)*494-80}
    for i,n in enumerate(ns):
        k+=1; f=n+'.dc.html'; c['boards'][f]={'x':i*494,'y':y,'w':414,'h':868,'title':f'{k}. '+(S.get(n) or KEEP[n]),'radius':62,'is_interactive':True}; c['order'].append(f)
c['pages']=[]; c['launch']={'view':'canvas'}
json.dump(c,open(R+'canvas.json','w'),ensure_ascii=False)
import os
fs={f[:-8] for f in os.listdir(R) if f.endswith('.dc.html')}; al={n for _,x in rows for n in x}
print(k,'missing',al-fs,'extra',fs-al,'bad links',{(n,m) for n in al for m in re.findall(r'href="(\w+)\.dc',open(R+n+'.dc.html').read())}-{(n,m) for n in al for m in al if m in al})
import subprocess; subprocess.run(["python3","finish.py"],check=True)
