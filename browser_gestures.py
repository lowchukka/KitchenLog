# Isolated Chromium DOM/gesture test; no real service worker or IndexedDB.
import re, pathlib, os
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parents[1]
html=(root/'index.html').read_text();js=(root/'app.js').read_text()
# Replace only persistence/startup external interactions in fixture; runtime gesture/UI code unchanged.
js=re.sub(r'async function open\(\)\{.*?\nasync function write\(state\)\{[^\n]*\}', 'async function open(){return fresh()}\nasync function write(state){window.saved=validate(state);return window.saved;}',js,count=1,flags=re.S)
js=js.replace('const id=()=>crypto.randomUUID();',"const id=()=> 'synthetic-'+Math.random().toString(36).slice(2);")
js=js.replace("if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js',{updateViaCache:'none'}).catch(()=>toast('Offline-Installation nicht verfügbar.'));",'')
html=re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]+>','',html)
html=re.sub(r'<script type="module">.*?</script>',lambda _: '<script type="module">'+js+'</script>',html,flags=re.S)
html=re.sub(r'<link rel="(?:manifest|apple-touch-icon|icon)"[^>]+>','',html).replace('<img src="icon-192.png" alt="">','')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox']);c=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True);page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html);page.locator('#shell').wait_for();page.wait_for_timeout(50)
 def click(sel):page.locator(sel).click();page.wait_for_timeout(60)
 def touch(kind,sel,x,y,extra=False):
  page.evaluate('''([kind,sel,x,y,extra])=>{const el=document.querySelector(sel), t=new Touch({identifier:1,target:el,clientX:x,clientY:y});const t2=new Touch({identifier:2,target:el,clientX:x+5,clientY:y});el.dispatchEvent(new TouchEvent(kind,{bubbles:true,cancelable:true,touches:kind==='touchend'||kind==='touchcancel'?[]:extra?[t,t2]:[t],changedTouches:[t]}));}''',[kind,sel,x,y,extra])
 def center(sel):
  bb=page.locator(sel).bounding_box();return bb['x']+bb['width']/2,bb['y']+bb['height']/2
 def swipe(sel,x,y,dx,dy=0):
  touch('touchstart',sel,x,y);touch('touchmove',sel,x+dx,y+dy);touch('touchend',sel,x+dx,y+dy);page.wait_for_timeout(550)
 def order():return page.locator('#home-modules > .tile').evaluate_all('(nodes)=>nodes.map(n=>n.dataset.layoutId)')
 def drag(src,dest,dy=0):
  x,y=center(src);xx,yy=center(dest);yy+=dy;touch('touchstart',src,x,y);page.wait_for_timeout(530);assert page.locator('.layout-picked').count()==1;touch('touchmove',src,xx,yy);assert page.locator('.layout-marker:visible').count()==1;touch('touchend',src,xx,yy);page.wait_for_timeout(750)
 assert order()[:2]==['recipes','baking'];drag('[data-layout-id=recipes]','[data-layout-id=baking]');assert order()[:2]==['baking','recipes'];assert page.evaluate('saved.settings.order.slice(0,2)')==['baking','recipes'];
 # vertical within grid
 drag('[data-layout-id=baking]','[data-layout-id=tools]');assert order()[:3]==['recipes','tools','baking'];
 # group vertical
 drag('[data-layout-id=quick]','[data-layout-id=stats]',dy=15);assert page.evaluate('saved.settings.sections')==['stats','quick','modules']
 # verify cancel does not trigger click or reorder
 old=order();x,y=center('[data-layout-id=recipes]');touch('touchstart','[data-layout-id=recipes]',x,y);page.wait_for_timeout(530);touch('touchcancel','[data-layout-id=recipes]',x,y);assert page.locator('.layout-ghost').count()==0;assert order()==old;page.wait_for_timeout(750)
 # nav swipe one visible item, no wrapping
 x,y=center('#nav');swipe('#nav',x,y,-100);assert page.locator('#nav .active').inner_text()=='Rezepte';swipe('#nav',x,y,-100);assert page.locator('#nav .active').inner_text()=='Tools';swipe('#nav',x,y,-100);assert page.locator('#nav .active').inner_text()=='Einstellungen';swipe('#nav',x,y,-100);assert page.locator('#nav .active').inner_text()=='Einstellungen';
 click('[data-action="page:update"]');assert page.locator('h2').first.inner_text()=='App aktualisieren';swipe('#main',10,170,100);assert page.locator('h2').first.inner_text()=='Einstellungen';
 click('[data-action="page:home"]');click('[data-action="page:plan"]');before=page.locator('[data-content-swipe] .row strong').inner_text();x,y=center('[data-content-swipe]');swipe('[data-content-swipe]',x,y,-100);after=page.locator('[data-content-swipe] .row strong').inner_text();assert before!=after;swipe('[data-content-swipe]',x,y,100);assert page.locator('[data-content-swipe] .row strong').inner_text()==before
 click('#nav [data-action="page:home"]');click('[data-action=new]');page.locator('input[name=name]').fill('Synthetischer Entwurf');swipe('#main',10,160,100);assert page.locator('#recipe-form').count()==1;assert page.locator('input[name=name]').input_value()=='Synthetischer Entwurf';page.on('dialog',lambda d:d.accept());click('#nav [data-action="page:settings"]');click('[data-action="theme:light"]');assert page.locator('html').get_attribute('data-theme')=='light';click('#nav [data-action="page:home"]');assert order()==old;
 assert not errors,errors;print('PASS: isolated Chromium DOM synthetic-touch: horizontal and vertical reorder, saved order, cancellation, navigation swipe, no wrap, settings back, week swipe, dirty form protection, theme/persistence in simulated store.');b.close()
