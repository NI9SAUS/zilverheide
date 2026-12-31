#!/usr/bin/env python3
"""Bouwt beide versies van Zilverheide uit spel.html en data/.

  python3 bron/bouw.py                  app-versie in de hoofdmap (GitHub Pages)
  python3 bron/bouw.py --los PAD        ook de versie in een enkel bestand, voor Claude

In spel.html staat {{naam}} waar een bestand uit data/ in komt.
"""
import re,sys,os,json,base64,hashlib,subprocess,tempfile
B=os.path.dirname(os.path.abspath(__file__))+'/';O=os.path.dirname(B[:-1])+'/'
MM=json.load(open(B+'data/makers-modellen.json'));MG=json.load(open(B+'data/makers-geluid.json'))
los=re.sub(r'\{\{([\w.-]+)\}\}',lambda m:base64.b64encode(open(B+'data/'+m[1],'rb').read()).decode(),open(B+'spel.html').read())
# taalfouten in de code meteen melden
js=max(re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>',los,re.S),key=len)
with tempfile.NamedTemporaryFile('w',suffix='.js',delete=False) as f:f.write(js)
c=subprocess.run(['node','--check',f.name],capture_output=True,text=True);os.unlink(f.name)
if c.returncode:sys.exit(c.stderr[-1500:])
if '--los' in sys.argv:open(sys.argv[sys.argv.index('--los')+1],'w').write(los)
h=los
def r(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a[:90]);h=h.replace(a,b)
h=re.sub(r'<meta name="claude:search"[^>]*>\n?','',h)
r('maximum-scale=1,user-scalable=no">','''maximum-scale=1,user-scalable=no,viewport-fit=cover">
<meta name="robots" content="noindex">
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="Zilverheide">
<meta name="theme-color" content="#0d1512"><link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png">''')
h,n=re.subn(r'<link href="https://fonts.googleapis[^>]*>','',h);assert n==1
r('<style>\n','<style>\n@font-face{font-family:Archivo;font-weight:400 900;font-stretch:62% 125%;font-display:swap;src:url(archivo.woff2) format("woff2")}\n')
r('</style>','''/* ruimte voor de camera-uitsparing en de streep onderaan */
/* iOS vervaagt een randje onder de statusbalk: begin daar net onder */
:root{--t:env(safe-area-inset-top,0px);--b:env(safe-area-inset-bottom,0px)}@media(display-mode:standalone){:root{--t:calc(env(safe-area-inset-top,0px) + min(16px,env(safe-area-inset-top,0px)))}}
@media(max-width:899px){#hole{top:calc(14px + var(--t))}#menuB{top:calc(12px + var(--t))}#right{top:calc(66px + var(--t))}#msg{top:calc(96px + var(--t))}#rep{top:calc(84px + var(--t))}#hud{--v:calc(14px + var(--b)*.6)}#hud::before{height:calc(120px + var(--t))}}
#toast{bottom:calc(16px + var(--b)*.6)}
.home header{padding-top:calc(24px + var(--t))}.deck{padding-bottom:calc(12px + var(--b)*.6)}
.pg{padding-top:calc(16px + var(--t));padding-bottom:calc(28px + var(--b))}.cov{margin-top:calc(-16px - var(--t));min-height:calc(36vh + var(--t))}.cov>button{top:calc(16px + var(--t))}
.kast .top{padding-top:calc(12px + var(--t))}.pnl{padding-bottom:calc(14px + var(--b)*.7)}
.gap{--b:0px}
</style>''')
r('https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js','three.min.js')
r("sy=max(118,","sy=max(118+$('hole').offsetTop-14,")
r('</script></body></html>',"</script><script>if('serviceWorker' in navigator){const had=navigator.serviceWorker.controller;navigator.serviceWorker.register('sw.js').then(r=>document.addEventListener('visibilitychange',()=>document.hidden||r.update().catch(()=>0)));navigator.serviceWorker.addEventListener('controllerchange',()=>{if(had&&document.querySelector('.home'))location.reload()})}</script></body></html>")
open(O+'index.html','w').write(h)
json.dump({"name":"Zilverheide Golf","short_name":"Zilverheide","lang":"en","start_url":"./","scope":"./","display":"standalone","orientation":"portrait","background_color":"#16241a","theme_color":"#0d1512","icons":[{"src":f"icon-{n}.png","sizes":f"{n}x{n}","type":"image/png","purpose":"any"} for n in(192,512)]},open(O+'manifest.webmanifest','w'),indent=1)
v=hashlib.sha1(h.encode()).hexdigest()[:8]
open(O+'sw.js','w').write("""// Keeps the game on the device so it also works offline.
const V='zilverheide-%s',F=['./','three.min.js','archivo.woff2','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('zilverheide-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
 e.respondWith(caches.open(V).then(c=>c.match(e.request.mode==='navigate'?'./':e.request,{ignoreSearch:true})).then(r=>r||fetch(e.request)))});
"""%v)
MOD=[f'- [{a}](https://sketchfab.com/3d-models/{u}) by {m}' for a,m,u,*_ in MM]
GEL=['- [%s](%s) by %s'%(a,u,m.replace("verwijderd account","deleted account").replace("publiek domein","public domain")) for a,m,u in MG]
open(O+'README.md','w').write('''# Zilverheide Golf

A golf game for phone and laptop. On a laptop you play in the browser. On an iPhone: open the page in Safari, tap Share and choose "Add to Home Screen".

Fan game, not affiliated with the brands mentioned.

- Sources and licenses of everything used: [CREDITS.md](CREDITS.md)
- The source is in `bron/`. Edit `bron/spel.html` and build with `python3 bron/bouw.py`. Never edit `index.html` by hand.
''')
open(O+'CREDITS.md','w').write('''# Credits

This file is written by `bron/bouw.py`. Add new sources in `bron/data/makers-*.json`.

## Code and type

- [three.js r128](https://github.com/mrdoob/three.js/tree/r128) (MIT)
- [ez-tree](https://github.com/dgreenheck/ez-tree) by Daniel Greenheck: tree shapes, leaf, bark and ground textures (MIT, license text in index.html)
- Archivo typeface (SIL Open Font License 1.1)

## Skies

Photos from [Poly Haven](https://polyhaven.com/hdris/skies) (CC0) by Greg Zaal, Jarod Guest, Sergej Majboroda and Dimitrios Savva, cropped and recolored.

## 3D models

From Sketchfab, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), simplified, re-posed and recolored for this game.

'''+'\n'.join(MOD)+'''

## Sounds

Trimmed and edited for this game. Licenses: [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), [CC0](https://creativecommons.org/publicdomain/zero/1.0/).

'''+'\n'.join(GEL)+'\n')
print('gebouwd: app %.1f MB, los %.1f MB'%(len(h)/1e6,len(los)/1e6))
