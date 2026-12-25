from t import *
async def go(p,mon,quit=False):
    b,g=await new(p); r=Run(g); await r.link('Start my first week'); await g.locator('input[type=checkbox]').check(); await r.link('Continue with Apple')
    await g.get_by_role('link',name='Quit' if quit else 'Cut back').click(); await g.wait_for_timeout(600)
    if not quit: await r.tap('Custom'); await r.tap('More drinks'); await r.link('Continue')
    await r.link('Next'); await r.link('Skip'); await r.link('Turn on reminders')
    for _ in range(mon): await r.tap('More',ms=60)
    for i in range(4): await r.tap('Next day' if i<3 else 'Finish',ms=300)
    await r.snap(600); print(mon,'|',(await r.h())[:120]); await r.link('Start today'); await r.snap(1200); t=await g.locator('#stage .screen:not(.out) p').last.inner_text(); print('   today:',t); return b,g,r
async def main():
  async with async_playwright() as p:
    b,g,r=await go(p,3); fr=r.fr
    await r.tap('Save',ms=1500); print('   saved:',await g.locator('#stage .screen:not(.out) p').last.inner_text()); await r.tap('Progress'); await g.get_by_role('button',name='Your first week').click(); await r.snap(1200); print('   week:',(await r.h())[:150]); await g.get_by_role('button',name='Monday').click(); await r.tap('Fewer drinks'); print('   edit:',(await r.h())[:60])
    # someone who set up on the old version
    await g.evaluate("()=>{const k='instead-demo-1',s=JSON.parse(localStorage[k]);delete s.pre;s.days[0]=3;localStorage[k]=JSON.stringify(s)}"); await g.reload(); await g.wait_for_timeout(1300); print('   old save:',await g.locator('#stage .screen:not(.out) p').last.inner_text()); await b.close()
    for m,q in ((8,False),(11,False),(2,True)): b,g,r=await go(p,m,q); fr+=r.fr; await b.close()
    sheet(fr,'s10.png',5,330)
asyncio.run(main())
