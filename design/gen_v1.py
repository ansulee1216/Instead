import json,re
R='project/'
A,B,D='/_blob/8e5dc4059814d69c1e4f831d13d38a77','/_blob/5363acaafdfa23f8b0b4aafead3e40d2','/_blob/74deaf7df7bdf558b3a176ae1f6708ca'
HEAD='''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>%s</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap">
<style>
body{margin:0}
button{font:inherit;letter-spacing:inherit;cursor:pointer}
a,button{color:#0a4fe0;text-decoration:none;transition:transform .5s cubic-bezier(.3,1.9,.4,1)}a:hover{color:#0a4fe0}a:active,button:active{transform:scale(1.03,.94)}
div{scrollbar-width:none}div::-webkit-scrollbar{display:none}
summary{list-style:none;cursor:pointer}summary::-webkit-details-marker{display:none}
@media (prefers-reduced-motion:reduce){a,button{transition:none}a:active,button:active{transform:none}}
</style>
</helmet>
<div style="width: 414px; height: 868px; box-sizing: border-box; padding: 12px; background: #0d1322; border-radius: 62px; font-family: -apple-system, BlinkMacSystemFont, Inter, system-ui, sans-serif; letter-spacing: -0.01em; color: #141b2b">
<div style="position: relative; width: 390px; height: 844px; overflow: hidden; border-radius: 50px; background: %s">
'''
FOOT='''</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":414,"height":868}}'>
class Component extends DCLogic {
%s
}
</script>
</body>
</html>
'''
PLAIN='renderVals() {\nreturn {};\n}'
def bar(c='#141b2b',time='9:41'):
    return f'''<div style="position: absolute; z-index: 5; left: 0; top: 0; width: 390px; box-sizing: border-box; padding: 17px 34px 0 42px; display: flex; justify-content: space-between; font-size: 16px; font-weight: 600; color: {c}"><span>{time}</span><svg aria-hidden="true" width="27" height="13" style="margin-top: 4px"><rect x=".5" y=".5" width="22" height="12" rx="4" fill="none" stroke="currentColor" opacity=".5"></rect><rect x="2" y="2" width="19" height="9" rx="2.5" fill="currentColor"></rect><rect x="24" y="4.5" width="2" height="4" rx="1" fill="currentColor" opacity=".5"></rect></svg></div>
<div style="position: absolute; z-index: 5; left: 137px; top: 12px; width: 116px; height: 33px; border-radius: 20px; background: #0d1322"></div>
'''
def sea(top,src=B): return f'<img src="{src}" alt="" style="position: absolute; left: 0; top: {top}px; width: 390px; height: 382px">\n<div style="position: absolute; left: 0; right: 0; bottom: 0; height: {max(120,844-top-70)}px; background: linear-gradient(rgba(6,66,214,0), rgba(6,66,214,{.38 if top<600 else .82}))"></div>\n'
CH='<svg aria-hidden="true" width="11" height="19" viewBox="0 0 11 19" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 2 2 9.5 9 17"></path></svg>'
GO='<svg aria-hidden="true" width="8" height="14" viewBox="0 0 8 14" fill="none" stroke="#8a97b3" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M1.5 1.5 6.5 7l-5 5.5"></path></svg>'
TK='<svg aria-hidden="true" width="17" height="17" viewBox="0 0 14 14" fill="none" stroke="%s" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7.4 6 10.2 11 4.4"></path></svg>'
def nav(left='',right='',c='#141b2b'):
    return f'<div style="position: absolute; z-index: 4; left: 24px; right: 24px; top: 58px; height: 44px; display: flex; align-items: center; justify-content: space-between; color: {c}">\n{left}\n{right}\n</div>\n'
LOGO='<span style="font-size: 19px; font-weight: 600; letter-spacing: -0.02em">Instead</span>'
def lnk(h,t,c='#141b2b'): return f'<a href="{h}.dc.html" style="display: flex; align-items: center; height: 44px; font-size: 16px; color: {c}">{t}</a>'
def back(h,c='#141b2b'): return f'<a href="{h}.dc.html" aria-label="Back" style="display: flex; align-items: center; width: 44px; height: 44px; color: {c}">{CH}</a>'
def muted(t): return f'<span style="font-size: 15px; color: #56607a">{t}</span>'
BLUE='color: #ffffff; background: radial-gradient(120% 70% at 50% -8%, rgba(255,255,255,.22), transparent 70%), linear-gradient(#1c69ff, #0a55f2); box-shadow: inset 0 1.5px 1px rgba(255,255,255,.55), inset 0 -7px 14px rgba(0,32,150,.32), inset 0 0 0 1px rgba(0,60,200,.25), 0 10px 24px rgba(10,85,242,.28)'
QUIET='color: #141b2b; background: radial-gradient(120% 80% at 50% -10%, #ffffff, transparent 75%), linear-gradient(#fafcff, #e2eeff); box-shadow: inset 0 1.5px 1px #ffffff, inset 0 -7px 14px rgba(70,130,230,.16), inset 0 0 0 1px rgba(40,100,210,.18), 0 8px 20px rgba(30,80,180,.12)'
WHITE='color: #0a4fe0; background: linear-gradient(#ffffff, #e4efff); box-shadow: inset 0 -7px 14px rgba(60,125,235,.2), 0 10px 24px rgba(0,20,110,.26)'
CLEAR='color: #ffffff; background: rgba(255,255,255,.14); box-shadow: inset 0 1.5px 1px rgba(255,255,255,.45), inset 0 0 0 1px rgba(255,255,255,.24)'
RED='color: #ffffff; background: linear-gradient(#cf2550, #b3123f); box-shadow: inset 0 1.5px 1px rgba(255,255,255,.4), inset 0 -7px 14px rgba(80,0,25,.25), 0 10px 22px rgba(179,18,63,.22)'
def btn(h,t,s=BLUE,w='',pad=28): return f'<a href="{h}.dc.html" style="display: flex; align-items: center; justify-content: center; box-sizing: border-box; height: 58px; padding: 0 {pad}px; border-radius: 999px; font-size: 18px; font-weight: 500; white-space: nowrap; {w}{s}">{t}</a>'
def foot(b,bottom=40): return f'<div style="position: absolute; z-index: 3; left: 24px; right: 24px; bottom: {bottom}px; display: flex; flex-direction: column; gap: 14px">\n{b}\n</div>\n'
def h1(t,size=42,al='left',c=''): return f'<h1 style="margin: 0; font-size: {size}px; line-height: 1.05; font-weight: 600; letter-spacing: -0.045em; text-align: {al}; {c}">{t}</h1>'
def p(t,m=14,size=18,c='#56607a',al='left'): return f'<p style="margin: {m}px 0 0; font-size: {size}px; line-height: 1.45; text-wrap: balance; color: {c}; text-align: {al}">{t}</p>'
def col(top,inner,al='stretch',extra=''): return f'<div style="position: absolute; z-index: 2; left: 24px; right: 24px; top: {top}px; display: flex; flex-direction: column; align-items: {al}; {extra}">\n{inner}\n</div>\n'
def ln(*x): return ''.join(f'<span style="display: block; white-space: nowrap">{i}</span>' for i in x)
def tabs(n):
    o='<nav aria-label="Main" style="position: absolute; z-index: 4; left: 50%; bottom: 28px; transform: translateX(-50%); display: flex; padding: 5px; border-radius: 999px; background: rgba(3,36,140,.34); box-shadow: inset 0 0 0 1px rgba(255,255,255,.26); font-size: 17px; font-weight: 500">\n'
    for i,(t,h) in enumerate((('Today','Today'),('Progress','Progress'),('You','You'))):
        s='background: #ffffff; color: #0a4fe0; font-weight: 600' if i==n else 'color: #ffffff'
        o+=f'<a href="{h}.dc.html" style="display: flex; align-items: center; height: 46px; padding: 0 23px; border-radius: 999px; {s}">{t}</a>\n'
    return o+'</nav>\n'
BUB={'g':'background: radial-gradient(circle at 32% 22%, rgba(255,255,255,.85) 0 7%, transparent 30%), linear-gradient(#3585ff, #0a4fe0); box-shadow: inset 0 1.5px 1px rgba(255,255,255,.55), inset 0 -9px 16px rgba(0,28,140,.4), 0 9px 18px rgba(10,60,200,.32)',
 'o':'background: radial-gradient(circle at 32% 24%, #ffffff 0 9%, transparent 34%), linear-gradient(rgba(255,255,255,.86), rgba(214,232,255,.86)); box-shadow: inset 0 0 0 1.5px rgba(40,105,220,.24), inset 0 -8px 14px rgba(70,135,240,.2), 0 6px 14px rgba(20,70,170,.12)',
 'd':'background: linear-gradient(#cfdcf2, #b4c9ec); box-shadow: inset 0 0 0 1.5px rgba(40,80,160,.3), 0 6px 14px rgba(20,70,170,.12)'}
def week(st,sel,top=566):
    o=f'<div style="position: absolute; z-index: 3; left: 18px; right: 18px; top: {top}px; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); gap: 4px">\n'
    for i,(d,s) in enumerate(zip('Mon Tue Wed Thu Fri Sat Sun'.split(),st)):
        y=[0,5,4,6,1,4,0][i]; ring='outline: 3px solid #06245f; outline-offset: 3px; ' if i==sel else ''
        o+=f'<div style="display: flex; flex-direction: column; align-items: center; gap: 10px; font-size: 15px; font-weight: {700 if i==sel else 500}; color: #06245f"><span style="display: grid; place-items: center; width: 46px; height: 46px; margin-top: {y}px; margin-bottom: {6-y}px; border-radius: 50%; {ring}{BUB[s]}">{TK%"#fff" if s=="g" else ""}</span>{d}</div>\n'
    return o+'</div>\n'
def pool(t,b=108): return f'<p style="position: absolute; z-index: 3; left: 24px; right: 24px; bottom: {b}px; margin: 0; text-align: center; font-size: 19px; font-weight: 500; color: #ffffff">{t}</p>\n'
def row(l,r='',h='',last=False,c='#141b2b',big=False,H=58):
    b='' if last else 'border-bottom: 1px solid rgba(16,48,120,.13); '
    rr=f'<span style="font-size: {25 if big else 17}px; {"font-weight: 600; letter-spacing: -0.03em; color: #141b2b" if big else "color: #56607a"}">{r}</span>' if r else ''
    s=f'{b}display: flex; align-items: center; justify-content: space-between; gap: 12px; min-height: {H}px; font-size: 17px; color: {"#56607a" if big else c}'
    inner=f'<span>{l}</span><span style="display: flex; align-items: center; gap: 12px">{rr}{GO if h else ""}</span>'
    return f'<a href="{h}.dc.html" style="{s}">{inner}</a>' if h else f'<div style="{s}">{inner}</div>'
S={}
def scr(name,title,body,bg='#ffffff',logic=PLAIN,time='9:41',sb='#141b2b'):
    S[name]=title; open(R+name+'.dc.html','w').write(HEAD%(re.sub(r'^\d+\. ','',title),bg)+bar(sb,time)+body+FOOT%logic)

# --- getting started
def step(n,t,d): return f'<div style="display: flex; gap: 18px; align-items: flex-start"><span style="flex: none; display: grid; place-items: center; width: 40px; height: 40px; border-radius: 50%; background: #e8f1ff; color: #0a4fe0; font-size: 18px; font-weight: 600">{n}</span><div><h2 style="margin: 0; font-size: 21px; line-height: 1.25; font-weight: 600; letter-spacing: -0.025em">{t}</h2><p style="margin: 3px 0 0; font-size: 17px; line-height: 1.4; color: #56607a">{d}</p></div></div>'
def faq(q,a): return f'<details style="border-top: 1px solid rgba(16,48,120,.13)"><summary style="display: flex; align-items: center; justify-content: space-between; min-height: 56px; font-size: 17px; font-weight: 500"><span>{q}</span><svg aria-hidden="true" width="15" height="15" viewBox="0 0 15 15" stroke="#0a5cff" stroke-width="2.2" stroke-linecap="round"><path d="M7.5 1.5v12M1.5 7.5h12"></path></svg></summary><p style="margin: 0 0 18px; font-size: 16px; line-height: 1.45; color: #56607a">{a}</p></details>'
scr('HowItWorks','2. How it works',sea(676)+nav(back('Main'))+
 '<div style="position: absolute; z-index: 2; left: 0; right: 0; top: 104px; height: 572px; overflow-y: auto; padding: 6px 24px 40px; box-sizing: border-box">\n'+h1('One tap a day.',40)+
 '\n<div style="display: flex; flex-direction: column; gap: 26px; margin: 34px 0 34px">\n'+step(1,'Pick a goal.','Quit, or just drink less.')+'\n'+step(2,'Check in once a day.','It takes three seconds.')+'\n'+step(3,'Finish the week.','We donate clean water.')+'\n</div>\n'+
 faq('Who pays for the water?','We do, up to 220 liters your first month.')+'\n'+faq('What if I slip?','You keep everything you’ve earned, and a new week is never far away.')+'\n'+faq('Do I have to quit completely?','No. You can set a weekly limit instead.')+'\n</div>\n'+foot(btn('SignIn','Start my first week',WHITE)))
scr('SignIn','3. Sign in',sea(596,A)+nav(back('Main'))+col(150,h1(ln('Save your','progress.'))+p('So your weeks stay with you if you change phones.')+
 '<div style="display: flex; flex-direction: column; gap: 14px; margin-top: 44px">'+btn('Goal','Continue with Apple','color: #ffffff; background: #0d1322')+btn('Goal','Continue with Google','color: #141b2b; background: #ffffff; box-shadow: inset 0 0 0 1.5px #9aa7c2')+'</div>'+
 '<label style="display: flex; align-items: center; gap: 12px; min-height: 44px; margin-top: 22px; font-size: 17px"><input type="checkbox" style="width: 22px; height: 22px; margin: 0; accent-color: #0a5cff">I’m 18 or older.</label>')+
 '<p style="position: absolute; z-index: 3; left: 40px; right: 40px; bottom: 44px; margin: 0; text-align: center; font-size: 15px; line-height: 1.45; color: #ffffff">By continuing, you agree to our Terms and <a href="Privacy.dc.html" style="color: #ffffff; text-decoration: underline">Privacy Policy</a>.</p>\n')
def opt(k,t,d): return f'<button type="button" onClick="{{{{ {k} }}}}" aria-pressed="{{{{ {k}On }}}}" style="display: flex; align-items: center; gap: 16px; width: 100%; box-sizing: border-box; padding: 19px 20px; border: 0; border-radius: 24px; background: #ffffff; text-align: left; color: #141b2b; box-shadow: {{{{ {k}Ring }}}}"><span style="flex: none; width: 24px; height: 24px; box-sizing: border-box; border-radius: 50%; background: #ffffff; border: {{{{ {k}Dot }}}}"></span><span><span style="display: block; font-size: 19px; font-weight: 600; letter-spacing: -0.02em">{t}</span><span style="display: block; margin-top: 2px; font-size: 16px; color: #56607a">{d}</span></span></button>'
def optv(k,cond): return f"{k}: () => this.setState({{ pick: '{k}' }}), {k}On: s === '{k}', {k}Ring: s === '{k}' ? 'inset 0 0 0 2.5px #0a5cff' : 'inset 0 0 0 1.5px #c3cde0', {k}Dot: s === '{k}' ? '7px solid #0a5cff' : '1.5px solid #9aa7c2',"
def stepper(minus,plus,out,lab,size=54): 
    b=f'display: grid; place-items: center; width: 58px; height: 58px; padding: 0 0 3px; border: 0; border-radius: 50%; font-size: 28px; line-height: 1; {QUIET}'
    return f'<div style="display: flex; align-items: center; justify-content: center; gap: 22px"><button type="button" onClick="{{{{ {minus} }}}}" aria-label="Less" style="{b}">−</button><output aria-label="{lab}" style="min-width: 118px; text-align: center; font-size: {size}px; line-height: 1; font-weight: 600; letter-spacing: -0.045em">{out}</output><button type="button" onClick="{{{{ {plus} }}}}" aria-label="More" style="{b}">+</button></div>'
def setup(name,title,n,prev,nxt,body,logic=PLAIN,label='Next',skip=True,top=640):
    scr(name,title,sea(top)+nav(back(prev),muted(f'{n} of 4'))+col(128,body)+foot(btn(nxt,label,WHITE)+(f'<a href="{nxt}.dc.html" style="display: flex; align-items: center; justify-content: center; height: 36px; font-size: 17px; color: #ffffff">Skip</a>' if skip else ''),26 if skip else 40),logic=logic)
setup('Goal','4. Pick a goal',1,'SignIn','Spend',h1('Pick your goal.',40)+p('Each week, I want to')+'<div style="display: flex; flex-direction: column; gap: 12px; margin-top: 24px">'+opt('quit','Drink no alcohol','Seven alcohol-free days.')+opt('less','Drink less','Stay within a weekly limit.')+'</div>'+
 '<sc-if value="{{ lessOn }}" hint-placeholder-val="{{ false }}"><div style="margin-top: 26px">'+stepper('down','up','{{ n }}','Most drinks in a week')+'<p style="margin: 8px 0 0; text-align: center; font-size: 16px; color: #56607a">drinks a week at most</p></div></sc-if>'+
 '<sc-if value="{{ quitOn }}" hint-placeholder-val="{{ true }}"><p style="margin: 28px 0 0; padding: 18px 20px; border-radius: 20px; background: #f3f7ff; font-size: 16px; line-height: 1.45; color: #3d4760"><b style="font-weight: 600; color: #141b2b">Drink heavily most days?</b> See a doctor before you stop. Stopping suddenly can be dangerous. <a href="Help.dc.html" style="text-decoration: underline">Get help</a></p></sc-if>',
 "state = { pick: 'quit', n: 4 };\nrenderVals() {\nconst s = this.state.pick;\nreturn {\n"+optv('quit',1)+'\n'+optv('less',1)+"\nn: this.state.n,\ndown: () => this.setState({ n: Math.max(1, this.state.n - 1) }),\nup: () => this.setState({ n: Math.min(30, this.state.n + 1) }),\n};\n}",skip=False)
setup('Spend','5. Weekly spending',2,'Goal','Why',h1(ln('What do you','spend on drinks?'),40)+p('A rough guess for one week is fine.')+'<div style="margin-top: 84px">'+stepper('down','up','{{ money }}','Dollars a week',60)+'</div>'+p('We use it to show how much you save.',84,16,al='center'),
 "state = { n: 35 };\nrenderVals() {\nreturn {\nmoney: '$' + this.state.n,\ndown: () => this.setState({ n: Math.max(5, this.state.n - 5) }),\nup: () => this.setState({ n: Math.min(500, this.state.n + 5) }),\n};\n}")
setup('Why','6. Your reason',3,'Spend','Reminder',h1(ln('Why are you','doing this?'),40)+p('We’ll show it back to you when a craving hits.')+'<label for="why" style="margin-top: 38px; font-size: 16px; color: #56607a">Your reason</label><textarea id="why" rows="3" style="margin-top: 8px; box-sizing: border-box; width: 100%; padding: 18px 20px; border: 1.5px solid #9aa7c2; border-radius: 22px; resize: none; font: 500 20px/1.4 -apple-system, BlinkMacSystemFont, Inter, system-ui, sans-serif; letter-spacing: -0.015em; color: #141b2b">Better sleep, clearer mornings</textarea>')
NOTE='<div style="display: flex; gap: 14px; align-items: center; padding: 16px 18px; border-radius: 24px; background: %s"><span style="flex: none; width: 42px; height: 42px; border-radius: 11px; background: linear-gradient(#ffffff 42%%, #5aa8ff 43%%, #0a5cff); box-shadow: inset 0 0 0 1px rgba(16,48,120,.12)"></span><span><b style="display: block; font-size: 17px; font-weight: 600; color: #141b2b">How did today go?</b><span style="display: block; font-size: 16px; color: #56607a">It takes 3 seconds.</span></span></div>'
setup('Reminder','7. Daily reminder',4,'Why','Today',h1(ln('When should','we check in?'),40)+'<div style="display: flex; flex-direction: column; gap: 12px; margin-top: 28px">'+opt('eve','Same evening','9:00 PM')+opt('morn','Next morning','10:00 AM')+'</div>'+
 '<p style="margin: 34px 0 10px; font-size: 16px; color: #56607a">Your reminder will look like this</p>'+'<a href="LockScreen.dc.html" style="display: block">'+NOTE%'#eef4ff'+'</a>'+p('It never mentions drinking.',12,16),
 "state = { pick: 'eve' };\nrenderVals() {\nconst s = this.state.pick;\nreturn {\n"+optv('eve',1)+'\n'+optv('morn',1)+"\n};\n}",label='Turn on reminders')

# --- every day
scr('LockScreen','8. Reminder on the lock screen',f'<img src="{D}" alt="" style="position: absolute; left: 0; top: 0; width: 390px; height: 844px">\n'+
 '<div style="position: absolute; left: 0; right: 0; top: 92px; text-align: center; color: #ffffff"><div style="font-size: 21px; font-weight: 500">Friday, January 8</div><div style="font-size: 92px; line-height: 1.05; font-weight: 600; letter-spacing: -0.045em">9:00</div></div>\n'+
 '<div style="position: absolute; left: 14px; right: 14px; top: 420px; display: flex; flex-direction: column; gap: 12px">'+NOTE%'rgba(255,255,255,.95)'+
 '<div style="border-radius: 24px; overflow: hidden; background: rgba(255,255,255,.95); font-size: 18px; font-weight: 500; text-align: center"><a href="TodayGood.dc.html" style="display: block; padding: 17px 0">On track</a><a href="TodaySlip.dc.html" style="display: block; padding: 17px 0; border-top: 1px solid rgba(16,48,120,.15)">Not today</a></div></div>\n',bg='#0a4fe0',time='',sb='#ffffff')
CR='<a href="Craving.dc.html" style="display: flex; align-items: center; height: 44px; margin-top: 12px; font-size: 17px">Having a craving?</a>'
def today(name,title,head,sub,acts,st,sel,pl,craving=True):
    scr(name,title,sea(560)+nav(LOGO,lnk('Help','Get help'))+col(146,h1(head,42,'center')+(p(sub,16,19,al='center') if sub else '')+f'<div style="display: flex; flex-direction: column; align-items: center; margin-top: 30px">{acts}{CR if craving else ""}</div>','center')+week(st,sel)+pool(pl)+tabs(0))
yn='<div style="display: flex; gap: 14px">'+btn('TodayGood','Yes, I did',pad=30)+btn('TodaySlip','I had a drink',QUIET,pad=28)+'</div>'
today('Today','9. Today',ln('Did you stay','alcohol-free','today?'),'',yn,'ggggooo',4,'3 good days to go')
today('TodayGood','10. After a good day','5 good days.','See you tomorrow.',btn('Today','Change answer',QUIET),'gggggoo',4,'<a href="GoodWeek.dc.html" style="color: #ffffff">2 good days to go</a>')
today('TodaySlip','11. After a drink',ln('Thanks for','being honest.'),'You keep everything you’ve earned.',btn('Today','Change answer',QUIET),'ggggdoo',4,'A new week starts Monday')
scr('TodayLimit','12. Today, with a weekly limit',sea(560)+nav(LOGO,lnk('Help','Get help'))+col(146,h1(ln('How many','drinks today?'),42,'center')+p('1 of 4 so far this week',16,19,al='center')+'<div style="margin-top: 30px">'+stepper('down','up','{{ n }}','Drinks today')+'</div><div style="margin-top: 30px">'+btn('TodayGood','Save',pad=52)+'</div>'+CR,'center')+week('ggggooo',4)+pool('3 days left this week')+tabs(0),
 logic="state = { n: 0 };\nrenderVals() {\nreturn {\nn: this.state.n,\ndown: () => this.setState({ n: Math.max(0, this.state.n - 1) }),\nup: () => this.setState({ n: Math.min(20, this.state.n + 1) }),\n};\n}")
today('GoodWeek','13. A good week','You did it.','You’re donating 55 liters.',btn('Progress','See my progress'),'ggggggg',6,'Next week starts Monday',False)

# --- cravings and help
scr('Craving','14. Craving timer',f'<img src="{D}" alt="" style="position: absolute; left: 0; top: 0; width: 390px; height: 844px">\n'+nav(back('Today','#ffffff'))+
 col(134,h1(ln('Give it','ten minutes.'),42,'center','color: #ffffff')+p('Cravings often ease if you wait.',16,18,'#ffffff','center')+'<div role="timer" style="margin-top: 50px; text-align: center; font-size: 104px; line-height: 1; font-weight: 600; letter-spacing: -0.055em; font-variant-numeric: tabular-nums; color: #ffffff">{{ clock }}</div>'+
 '<div style="margin-top: 52px; padding: 20px 22px; border-radius: 26px; background: rgba(255,255,255,.14); box-shadow: inset 0 0 0 1px rgba(255,255,255,.22); text-align: center; color: #ffffff"><span style="display: block; font-size: 16px">You’re doing this for</span><span style="display: block; margin-top: 4px; font-size: 21px; line-height: 1.3; font-weight: 600; letter-spacing: -0.02em">Better sleep, clearer mornings</span></div>'+p('Drink some water. Change rooms. Text a friend.',22,17,'#ffffff','center'))+
 foot(btn('CravingDone','I’m okay now',WHITE)+btn('Help','I need more help',CLEAR)),bg='#0a4fe0',sb='#ffffff',
 logic="state = { t: 600 };\ncomponentDidMount() {\nthis.timer = setInterval(() => this.setState({ t: Math.max(0, this.state.t - 1) }), 1000);\n}\ncomponentWillUnmount() {\nclearInterval(this.timer);\n}\nrenderVals() {\nconst t = this.state.t;\nreturn { clock: t ? Math.floor(t / 60) + ':' + String(t % 60).padStart(2, '0') : 'Done' };\n}")
scr('CravingDone','15. Craving passed',sea(540,A)+nav(LOGO)+col(196,h1(ln('That one','passed.'),46,'center')+p('Each time you wait it out, you know you can.',18,19,al='center')+'<div style="margin-top: 34px">'+btn('Today','Back to today',pad=34)+'</div>','center'))
def hb(t,d,b=''): return f'<section style="padding: 20px 0; border-top: 1px solid rgba(16,48,120,.13)"><h2 style="margin: 0; font-size: 19px; font-weight: 600; letter-spacing: -0.02em">{t}</h2><p style="margin: 6px 0 0; font-size: 16px; line-height: 1.45; color: #56607a">{d}</p>{b}</section>'
def call(t): return f'<button type="button" style="display: flex; align-items: center; justify-content: center; width: 100%; height: 52px; margin-top: 14px; border: 0; border-radius: 999px; font-size: 17px; font-weight: 500; {QUIET}">{t}</button>'
scr('Help','16. Get help',nav(back('Today'))+'<div style="position: absolute; z-index: 2; left: 0; right: 0; top: 104px; bottom: 0; overflow-y: auto; box-sizing: border-box; padding: 6px 24px 40px">'+h1('Get help.',40)+'<div style="height: 22px"></div>'+
 hb('In an emergency','Call 911 for a seizure, confusion, or seeing or hearing things that aren’t there after stopping or cutting back.',call('Call 911'))+hb('In crisis','Someone is there 24/7.',call('Call or text 988'))+hb('Talk to someone','SAMHSA National Helpline. Free, confidential, open 24/7.',call('Call 1-800-662-4357'))+hb('Before you stop','See a doctor if you drink heavily most days, or feel shaky, sweaty or sick between drinks.')+hb('Outside the US','Call your local emergency number. A local doctor can point you to services near you.')+'</div>\n')

# --- progress
def grid(rows):
    o='<div style="display: grid; gap: 10px; margin-top: 28px">'
    for i,r in enumerate(rows,1):
        o+=f'<a href="Week.dc.html" aria-label="Open week {i}" style="display: grid; grid-template-columns: 74px repeat(7, minmax(0, 1fr)); align-items: center; font-size: 15px; color: #56607a"><span>Week {i}</span>'
        for s in r: o+=f'<span style="justify-self: center; display: grid; place-items: center; width: 27px; height: 27px; box-sizing: border-box; border-radius: 50%; {"background: #0a5cff" if s=="g" else "background: #cfdcf2" if s=="d" else "border: 1.5px solid #c3cde0"}">{(TK%"#fff").replace("17","14") if s=="g" else ""}</span>'
        o+='</a>'
    return o+'</div>'
def prog(name,title,head,rows,a,b,c):
    scr(name,title,sea(664)+nav(LOGO,lnk('Help','Get help'))+col(122,h1(head,42)+grid(rows)+'<div style="margin-top: 22px; border-top: 1px solid rgba(16,48,120,.13)">'+row('Money saved',a,big=True)+row('Alcohol-free days',b,big=True)+row('Water being donated',c,'Water',True,big=True)+'</div>')+tabs(1))
prog('Progress','17. Progress',ln('3 successful','weeks'),['ggggggg','ggggggg','ggggddg','ggggggg'],'$130','26','165 liters')
prog('ProgressEmpty','18. Progress on day one',ln('Your first','week'),['ooooooo'],'$0','0','0 liters')
def dr(d,g,last=False):
    dot='background: #0a5cff' if g else 'background: #cfdcf2'
    return f'<div style="display: flex; align-items: center; justify-content: space-between; min-height: 56px; {"" if last else "border-bottom: 1px solid rgba(16,48,120,.13); "}font-size: 17px"><span style="display: flex; align-items: center; gap: 14px"><span style="width: 14px; height: 14px; border-radius: 50%; {dot}"></span>{d}</span><button type="button" style="height: 44px; padding: 0; border: 0; background: none; font-size: 17px; color: {"#56607a" if g else "#141b2b"}">{"Alcohol-free" if g else "Had a drink"}</button></div>'
scr('Week','19. One week up close',sea(664)+nav(back('Progress'))+col(114,h1('Week 3',42)+p('5 of 7 days. Tap a day to change it.',10)+'<div style="margin-top: 18px">'+''.join(dr(d,g,d=='Sunday') for d,g in zip('Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split(),(1,1,1,1,0,0,1)))+'</div>')+tabs(1))
W='border-top: 1px solid rgba(255,255,255,.28); '
def wr(l,r): return f'<div style="{W}display: flex; align-items: center; justify-content: space-between; min-height: 64px; font-size: 18px"><span>{l}</span><span style="font-size: 23px; font-weight: 600; letter-spacing: -0.03em">{r}</span></div>'
scr('Water','20. The water we share',f'<img src="{D}" alt="" style="position: absolute; left: 0; top: 0; width: 390px; height: 844px">\n'+nav(back('Progress','#ffffff'))+col(150,p('Together, we’re donating',0,20,'#ffffff','center')+'<div style="margin-top: 12px; text-align: center; font-size: 84px; line-height: 1; font-weight: 600; letter-spacing: -0.055em">41,745</div>'+p('liters of clean water.',12,20,'#ffffff','center')+'<div style="margin-top: 120px">'+wr('From you','165 liters')+wr('Next donation','February 1')+
 f'<details style="{W}"><summary style="display: flex; align-items: center; justify-content: space-between; min-height: 60px; font-size: 18px"><span>How we do it</span><svg aria-hidden="true" width="15" height="15" viewBox="0 0 15 15" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><path d="M7.5 1.5v12M1.5 7.5h12"></path></svg></summary><p style="margin: 0 0 12px; font-size: 15px; line-height: 1.5">Instead gives 5 cents to charity: water for each good week, up to $50 this round. By their average, 5 cents covers about 55 liters. We aren’t affiliated with them.</p></details></div>',extra='color: #ffffff'),bg='#0a4fe0',sb='#ffffff')

# --- you
def you(extra=''):
    return sea(676)+nav(LOGO)+col(114,h1('You',42)+'<div style="margin-top: 14px">'+row('My goal','No alcohol','Goal',H=54)+row('Weekly spending','$35','Spend',H=54)+row('My reason','','Why',H=54)+row('Daily reminder','9:00 PM','Reminder',H=54)+row('Plans','Free','Plans',H=54)+row('Privacy','','Privacy',H=54)+row('Get help','','Help',H=54)+row('Sign out','','Main',H=54)+row('Delete account','','DeleteAccount',True,'#b3123f',H=54)+'</div>')+tabs(2)+extra
scr('You','21. You',you())
def plan(n,pr,tag,items,hot=False):
    li=''.join(f'<li style="display: flex; align-items: center; gap: 10px">{TK%"#0a5cff"}{i}</li>' for i in items)
    return f'<section style="padding: 22px 22px 24px; border-radius: 28px; background: #ffffff; box-shadow: inset 0 0 0 {"2.5px #0a5cff" if hot else "1.5px #c3cde0"}"><div style="display: flex; align-items: center; justify-content: space-between"><h2 style="margin: 0; font-size: 22px; font-weight: 600; letter-spacing: -0.03em">{n}</h2><span style="padding: 5px 12px; border-radius: 99px; background: #e8f1ff; font-size: 14px; font-weight: 500; color: #0a4fe0">{tag}</span></div><p style="margin: 6px 0 14px; font-size: 17px; color: #56607a"><b style="font-size: 30px; font-weight: 600; letter-spacing: -0.04em; color: #141b2b">{pr}</b>{" a month" if pr!="$0" else ""}</p><ul style="margin: 0; padding: 0; list-style: none; display: grid; gap: 9px; font-size: 16px">{li}</ul></section>'
scr('Plans','22. Plans',nav(back('You'))+'<div style="position: absolute; z-index: 2; left: 0; right: 0; top: 104px; bottom: 0; overflow-y: auto; box-sizing: border-box; padding: 6px 24px 36px">'+h1('Tracking is free.',40)+'<div style="display: flex; flex-direction: column; gap: 14px; margin-top: 26px">'+
 plan('Free','$0','Your plan',['Daily check-ins and reminders','Craving timer','Four weeks of donations'],True)+plan('Plus','$3','Coming soon',['Weekly takeaways','A deeper look at your progress'])+plan('Impact','$7','Coming soon',['Everything in Plus','Donation reports','Goals with friends'])+'</div></div>\n')
def pv(t,xs): return f'<section style="margin-top: 30px"><h2 style="margin: 0; font-size: 21px; font-weight: 600; letter-spacing: -0.025em">{t}</h2><ul style="margin: 12px 0 0; padding: 0; list-style: none">'+''.join(f'<li style="padding: 13px 0; border-top: 1px solid rgba(16,48,120,.13); font-size: 17px; line-height: 1.4; color: #3d4760">{x}</li>' for x in xs)+'</ul></section>'
scr('Privacy','23. Privacy',sea(690)+nav(back('You'))+col(110,h1(ln('Your answers','are yours.'),40)+pv('What we save',['Your email, so you can sign in','Your check-ins, so you don’t lose them','Your good weeks, to count the water'])+pv('What we never do',['Sell your data','Show you ads','Tell anyone how you’re doing']))+foot('<a href="You.dc.html" style="display: flex; align-items: center; justify-content: center; height: 44px; font-size: 17px; font-weight: 500; color: #ffffff; text-decoration: underline">Read the full policy</a>',34))
scr('DeleteAccount','24. Delete account',you('<div style="position: absolute; z-index: 6; inset: 0; background: rgba(8,24,72,.52)"></div>\n<div style="position: absolute; z-index: 7; left: 10px; right: 10px; bottom: 10px; box-sizing: border-box; padding: 32px 24px 26px; border-radius: 42px; background: #ffffff">'+h1('Delete everything?',32)+p('Your account, goal, check-ins and weeks will be gone for good.',12,17)+'<div style="display: flex; flex-direction: column; gap: 12px; margin-top: 26px">'+btn('Main','Delete my account',RED)+btn('You','Keep it',QUIET)+'</div></div>\n'))

rows=[('Getting started',['Main','HowItWorks','SignIn','Goal','Spend','Why','Reminder']),('Every day',['LockScreen','Today','TodayGood','TodaySlip','TodayLimit','GoodWeek']),('Cravings and help',['Craving','CravingDone','Help']),('Progress',['Progress','ProgressEmpty','Week','Water']),('You',['You','Plans','Privacy','DeleteAccount'])]
c=json.load(open(R+'canvas.json')); S['Main']='1. Cover'; c['boards']={};c['order']=[];c['notes']={}
for r,(t,ns) in enumerate(rows):
    y=r*1240; c['notes'][f't{r+1}']={'x':0,'y':y-240,'text':t,'kind':'title1','maxW':len(ns)*494-80}
    for i,n in enumerate(ns):
        f=n+'.dc.html'; c['boards'][f]={'x':i*494,'y':y,'w':414,'h':868,'title':S[n],'radius':62,'is_interactive':True}; c['order'].append(f)
json.dump(c,open(R+'canvas.json','w'),ensure_ascii=False)
print(len(S),sorted({m for n in S for m in re.findall(r'href="(\w+)\.dc',open(R+n+'.dc.html').read())}-set(S)))
