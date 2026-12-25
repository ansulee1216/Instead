# last pass on the design files: button style and water, safe to run again
import re,glob
from skin import skin
SEA,DEEP='b6d913923af1defda02e050bc255feff','de77c87e4a25b5852a87bbddf689caea'
for f in glob.glob('project/*.dc.html'):
    s=o=open(f).read()
    s=re.sub(r'(<img src="/_blob/)(?:8e5dc4059814d69c1e4f831d13d38a77|5363acaafdfa23f8b0b4aafead3e40d2)("[^>]*height: 382px">)(?:\n<div style="position: absolute; left: 0; right: 0; bottom: 0; height: \d+px; background: linear-gradient\(rgba\(6,66,214[^>]*></div>)?',rf'\g<1>{SEA}\2',s)
    s=s.replace('74deaf7df7bdf558b3a176ae1f6708ca',DEEP); s=skin(s)
    if s!=o: open(f,'w').write(s)
