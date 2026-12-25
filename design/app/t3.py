from t import *
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=ARGS+['--enable-features=WebContentsForceDark'] if False else ARGS); g=await b.new_page(viewport={'width':720,'height':900},color_scheme='dark'); g.on('pageerror',lambda e:print('ERR',e))
    await g.goto(APP); await g.evaluate("document.documentElement.setAttribute('data-theme','dark');document.documentElement.style.colorScheme='dark'"); await g.wait_for_timeout(900); r=Run(g)
    await r.link('Start my first week'); await g.locator('input[type=checkbox]').check(); await r.snap(300); await r.link('Continue with Apple'); await g.get_by_role('link',name='Cut back').click(); await g.wait_for_timeout(600); await r.tap('Custom'); await r.snap(500); await r.tap('More drinks',ms=150); await r.snap(0); await r.link('Continue'); await r.link('Next'); await r.snap(300); await g.locator('textarea').fill('Better sleep'); await r.snap(300)
    print(await g.locator('textarea').evaluate('e=>[getComputedStyle(e).backgroundColor,getComputedStyle(e).color,getComputedStyle(e).colorScheme]'))
    sheet(r.fr,'s4.png',5,400); await b.close()
asyncio.run(main())
