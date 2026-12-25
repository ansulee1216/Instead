import asyncio,sys,os
HERE=os.path.dirname(os.path.abspath(__file__)); APP='file://'+os.path.abspath(HERE+'/../../app/index.html')
from playwright.async_api import async_playwright
from PIL import Image
OUT=HERE+'/shots/'; os.makedirs(OUT,exist_ok=True)
ARGS=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--allow-file-access-from-files']
class Run:
  def __init__(s,g): s.g=g; s.fr=[]
  async def snap(s,ms=1500):
    await s.g.wait_for_timeout(ms); await s.g.screenshot(path=OUT+'o.png'); s.fr.append(Image.open(OUT+'o.png').convert('RGB'))
  async def tap(s,name,role='button',ms=700):
    l=s.g.locator('#stage .screen:not(.out), #tabs, #sheet').get_by_role(role,name=name,exact=True).first
    await l.click(timeout=6000); await s.g.wait_for_timeout(ms)
  async def link(s,name,ms=700): await s.tap(name,'link',ms)
  async def h(s): return (await s.g.locator('#stage .screen:not(.out)').inner_text())[:110].replace('\n',' / ')
def sheet(fr,path,per=6,w=300):
  k=w/fr[0].width; hh=int(fr[0].height*k); o=Image.new('RGB',(per*w,((len(fr)+per-1)//per)*hh),'#888')
  for i,f in enumerate(fr): o.paste(f.resize((w-6,hh-6),Image.LANCZOS),(i%per*w,i//per*hh))
  o.save(OUT+path)
async def new(p,vw=390,vh=790,date='2026-12-25T21:00:00+09:00',scale=1):
  b=await p.chromium.launch(args=ARGS); c=await b.new_context(viewport={'width':vw,'height':vh},device_scale_factor=scale,timezone_id='Asia/Seoul',has_touch=vw<600); g=await c.new_page()
  g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.on('console',lambda m:m.type=='error' and 'ERR_' not in m.text and print('LOG',m.text[:300]))
  await c.route('**/fonts.g*/**',lambda r:r.abort()); await g.clock.install(time=__import__('datetime').datetime.fromisoformat(date)) if date else None
  await g.goto(APP); await g.wait_for_timeout(1200); return b,g
