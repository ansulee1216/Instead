import re
OLD_B='background: radial-gradient(120% 70% at 50% -8%, rgba(255,255,255,.22), transparent 70%), linear-gradient(#1c69ff, #0a55f2); box-shadow: inset 0 1.5px 1px rgba(255,255,255,.55), inset 0 -7px 14px rgba(0,32,150,.32), inset 0 0 0 1px rgba(0,60,200,.25), 0 10px 24px rgba(10,85,242,.28)'
OLD_Q='background: radial-gradient(120% 80% at 50% -10%, #ffffff, transparent 75%), linear-gradient(#fafcff, #e2eeff); box-shadow: inset 0 1.5px 1px #ffffff, inset 0 -7px 14px rgba(70,130,230,.16), inset 0 0 0 1px rgba(40,100,210,.18), 0 8px 20px rgba(30,80,180,.12)'
OLD_W='background: linear-gradient(#ffffff, #e4efff); box-shadow: inset 0 -7px 14px rgba(60,125,235,.2), 0 10px 24px rgba(0,20,110,.26)'
OLD_G='background: #ffffff; box-shadow: inset 0 0 0 1.5px #9aa7c2'
OLD_K='white-space: nowrap; color: #ffffff; background: #0d1322'
SH='0 1px 2px rgba(10,28,72,.22), 0 5px 12px rgba(10,28,72,.13)'
B=f'background: linear-gradient(#2a74ff, #0b57f6 45%, #0a50ec 62%, #4d99ff); box-shadow: inset 0 0 0 1px #0a37b4, {SH}'
Q=f'background: linear-gradient(#f3f6fb, #e9eef7 45%, #dde5f1 66%, #f4f8fe); box-shadow: inset 0 0 0 1px #8d9cb9, {SH}'
K='white-space: nowrap; color: #ffffff; background: linear-gradient(#2c3446, #0f1526 45%, #0b1020 62%, #333c52); box-shadow: inset 0 0 0 1px #05070e, '+SH
CSS='''.gl{position:relative;isolation:isolate}.gl::before{content:"";position:absolute;z-index:-1;left:8px;right:8px;top:3px;height:44%;border-radius:999px;pointer-events:none}
.gb{text-shadow:0 1px 1px rgba(4,30,120,.45)}.gb::before{background:linear-gradient(rgba(255,255,255,.54),rgba(255,255,255,.13))}
.gq::before{background:linear-gradient(#ffffff,rgba(255,255,255,.62))}.gk::before{background:linear-gradient(rgba(255,255,255,.36),rgba(255,255,255,.07))}
.gc::before{left:9px;right:9px;top:4px;height:30px;border-radius:28px 28px 16px 16px}.gr::before{left:9px;right:9px;top:3px;height:42%;border-radius:50%}
'''
def skin(h):
    for a,b in ((OLD_B,B),(OLD_Q,Q),(OLD_W,Q),(OLD_G,Q),(OLD_K,K)): h=h.replace(a,b)
    def tag(m):
        t=m[0]
        if 'class="gl' in t: return t
        k='gb' if B in t else 'gq' if Q in t else 'gk' if K in t else ''
        if not k: return t
        x=' gc' if 'height: 122px' in t else ' gr' if 'border-radius: 50%' in t else ''
        return re.sub(r'^<(a|button)',rf'<\1 class="gl {k}{x}"',t)
    h=re.sub(r'<(?:a|button)\b[^>]*>',tag,h)
    if '.gl{position' not in h and 'summary{list-style:none' in h: h=h.replace('summary{list-style:none',CSS+'summary{list-style:none',1)
    if '.gl{position' not in h and 'class="gl' in h and '</style>' in h: h=h.replace('</style>',CSS+'</style>',1)
    return h
