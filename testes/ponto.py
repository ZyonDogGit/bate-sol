# tela 1: depois do toque, arrastar o mapa acerta a posição da janela
from playwright.sync_api import sync_playwright as S
import re,http.server,threading,math
FAKE=re.search(r'FAKE="""(.*?)"""',open('fluxo.py').read(),re.S).group(1)
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(s,*a):pass
threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',8135),H).serve_forever,daemon=True).start()
C=math.cos(math.radians(10.9885))
with S() as p:
 b=p.chromium.launch();g=b.new_context(viewport={'width':390,'height':760},device_scale_factor=1.5,has_touch=True).new_page();g.on('pageerror',lambda e:print('ERR',e))
 g.route('**/fonts.g*/**',lambda r:r.abort());g.route('**/maps.googleapis.com/**',lambda r:r.fulfill(body=FAKE,content_type='text/javascript'));g.route('**/predios.js',lambda r:r.fulfill(body='export const around=async()=>[]',content_type='text/javascript'))
 g.add_init_script("localStorage.setItem('batesol-chave','%s')"%('A'*39))
 LL=lambda x,y:(-10.9885-y/111320,-37.0574+x/111320/C)
 def onde():
  a,o=g.evaluate('()=>[M.c.lat,M.c.lng]');return round((o+37.0574)*111320*C,1)+0.0,round((-10.9885-a)*111320,1)+0.0
 toca=lambda x,y:g.evaluate('()=>M.l.click({latLng:{lat:()=>%r,lng:()=>%r}})'%LL(x,y))
 centro=lambda x,y:'M.c={lat:%r,lng:%r};M.l.center_changed();'%LL(x,y)
 def novo():g.goto('http://127.0.0.1:8135/index.html');g.wait_for_timeout(300);g.evaluate('()=>M.setZoom(20)')
 novo();toca(0,0);g.evaluate('()=>M.l.idle()');print('toque:',onde(),g.inner_text('#sh').replace('\n',' | '));g.screenshot(path='p1.png')
 g.evaluate('()=>{M.l.dragstart();'+centro(2,-1)+centro(4,-3)+'M.l.idle()}');print('arrastou:',onde());print('continua marcado:',g.is_visible('#ok'))
 g.set_viewport_size({'width':360,'height':640});g.wait_for_timeout(100);g.screenshot(path='p2.png')
 g.click('#ok');g.wait_for_timeout(150);print('confirmou:',onde())
 # confirma antes de o mapa terminar de andar até o toque: vale o toque
 novo();g.evaluate('()=>M.l.idle()');toca(0,0);g.evaluate('()=>{'+centro(9,9)+'}');g.click('#ok');g.wait_for_timeout(150);print('confirmou no meio do movimento:',onde())
 novo();g.evaluate('()=>{M.l.dragstart();'+centro(5,5)+'M.l.idle()}');print('sem ponto:',g.is_visible('#ok'))
 toca(3,3);g.evaluate('()=>M.l.idle()');toca(-6,2);g.evaluate('()=>M.l.idle()');g.click('#ok');g.wait_for_timeout(150);print('tocou de novo:',onde())
 print('largura',g.evaluate('document.documentElement.scrollWidth-innerWidth'))
