from t import *
async def main():
  async with async_playwright() as p:
    b,g=await new(p); r=Run(g)
    await r.snap(500); await r.link('How it works'); await r.snap(1500); await r.link('Back'); await r.link('Start my first week'); await r.link('Continue with Google'); print(await r.h()); await r.snap(1200)
    await g.locator('input[type=checkbox]').check(); await r.link('Continue with Google'); await r.snap(1000)
    await g.get_by_role('link',name='Cut back').click(); await g.wait_for_timeout(600); await r.tap('Moderate'); await r.snap(); await r.link('Continue'); await r.link('Next'); await g.locator('textarea').fill('Feel sharp at work'); await r.snap(500); await r.link('Next'); await r.snap(900); await r.link('Turn on reminders'); await r.snap(900); print(await r.h())
    for i in range(4):
      await r.tap('More'); await r.tap('Next day' if i<3 else 'Finish')
    await r.snap(800); await r.link('Start today'); await r.snap(1500); print('today',await r.h())
    await r.tap('More'); await r.tap('Save',ms=2500); await r.snap(); print('saved',await r.h())
    await r.link('Having a craving?'); await r.snap(1200); await r.link('I’m okay now'); await r.snap(900); await r.link('Back to today')
    await r.tap('Progress'); await r.snap(900); await g.get_by_role('button',name='Your first week').click(); await r.snap(1200); print('week',await r.h())
    await r.tap('You'); await r.snap(900); await g.get_by_role('link',name='My Orb').click(); await r.snap(1500)
    await r.link('Back'); await r.tap('Today'); await r.tap('Skip ahead'); await r.snap(700)
    await r.tap('Tomorrow'); await r.snap(900); await g.get_by_role('link',name='I had a drink').click(); await r.snap(1500); print('sat',await r.h())
    for _ in range(8): await r.tap('More',ms=60)
    await r.tap('Save',ms=2000); await r.snap(); print('over',await r.h())
    sheet(r.fr,'s1.png'); await b.close()
asyncio.run(main())
