from t import *
from t2 import onboard
async def main():
  async with async_playwright() as p:
    b,g=await new(p,scale=2); r=Run(g); await onboard(r); await r.tap('Progress'); await r.snap(1500)
    await r.tap('Today'); await r.tap('Skip ahead'); await r.tap('Week five, after four good weeks'); await g.get_by_role('link',name='How did today go').click(); await g.wait_for_timeout(700); await r.link('Keep tracking for free'); await r.tap('Skip ahead'); await r.tap('Tomorrow'); await r.link('No drinks today',ms=1500)
    await r.tap('Progress'); await r.snap(1500); await r.snap(2500)
    st="()=>[...document.querySelectorAll('[role=region] canvas')].map(c=>c.style.opacity).join(' ')"
    print(await g.evaluate(st))
    R=g.get_by_role('region'); await R.evaluate("e=>e.scrollTo({left:-282*2,behavior:'smooth'})"); await g.wait_for_timeout(250); await r.snap(0); await r.snap(1800); print(await g.evaluate(st))
    await R.evaluate("e=>e.scrollTo({left:0,behavior:'smooth'})"); await r.snap(2500); print(await g.evaluate(st))
    await g.get_by_role('button',name='This week').click(); await r.snap(1200); print(await r.h()); await r.link('Back'); print(await r.h())
    sheet(r.fr,'s9.png',7,330); await b.close()
asyncio.run(main())
