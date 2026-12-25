from t import *
async def main():
  async with async_playwright() as p:
    b,g=await new(p,720,900,None,2); r=Run(g); hits=0
    for i in range(16):
      await g.mouse.move(250+i*14,560+(i%2)*40); await r.snap(900)
      # any color in the top rows of the canvas would mean a cut-off wave
      hits+=await g.evaluate("()=>{const c=document.querySelector('#sea canvas');const d=document.createElement('canvas');d.width=c.width;d.height=12;return new Promise(k=>requestAnimationFrame(()=>{const x=d.getContext('2d');x.drawImage(c,0,0);k(x.getImageData(0,0,d.width,12).data.some((v,i)=>i%4===3&&v>2)?1:0)}))}")
    print('cut-off frames',hits,await g.evaluate("[document.getElementById('sea').className,document.querySelector('#sea canvas').style.top]"))
    sheet([f.crop((460,840,980,1240)) for f in r.fr[::3]],'s8.png',3,520); await b.close()
asyncio.run(main())
