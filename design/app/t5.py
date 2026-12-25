from t import *
from t2 import onboard
async def main():
  async with async_playwright() as p:
    b,g=await new(p,scale=2); r=Run(g); await g.evaluate("document.querySelector('#sea canvas').dispatchEvent(new Event('webglcontextlost'))"); await r.snap(1500); print(await g.evaluate("[document.getElementById('sea').className,1,document.querySelector('#sea canvas')?.height]"))
    await r.link('How it works'); await r.snap(1500); await r.link('Back'); await r.link('Start my first week'); await r.snap(1500); await r.link('Back')
    await r.link('Start my first week'); await g.locator('input[type=checkbox]').check(); await r.link('Continue with Apple'); await r.snap(900); await g.get_by_role('link',name='Cut back').click(); await r.tap('Custom'); await r.snap(600); await r.link('Continue'); await r.link('Next'); await r.link('Skip'); await r.link('Turn on reminders')
    for i in range(4): await r.tap('Next day' if i<3 else 'Finish',ms=300)
    await r.link('Start today'); await r.snap(1200); await r.link('Having a craving?'); await r.snap(1500); await r.link('I’m okay now'); await r.snap(1500); await r.link('Back to today'); await r.tap('Skip ahead'); await r.tap('Tomorrow'); await r.snap(1500)
    await r.link('No drinks today',ms=2000); await r.snap(300); await r.tap('Progress'); await g.get_by_role('link',name='Water being donated').click(); await r.snap(2800)
    sheet(r.fr,'s6.png',6,390); await b.close()
if __name__=='__main__': asyncio.run(main())
